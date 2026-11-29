---
source: https://dlp.googleapis.com/$discovery/rest?version=v2
---

# Sensitive Data Protection (DLP) message schemas (dlp) (part 1/3)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/dlp/`.

### `GooglePrivacyDlpV2Action`

- A task to execute on the completion of a job. See https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-actions to learn more.
- Version: v2

### `GooglePrivacyDlpV2ActionDetails`

- The results of an Action.
- Version: v2

### `GooglePrivacyDlpV2ActivateJobTriggerRequest`

- Request message for ActivateJobTrigger.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2AdjustByImageFindings`

- AdjustmentRule condition for image findings. This rule is silently ignored if the content being inspected is not an image.
- Version: v2

### `GooglePrivacyDlpV2AdjustByMatchingInfoTypes`

- AdjustmentRule condition for matching infoTypes.
- Version: v2

### `GooglePrivacyDlpV2AdjustmentRule`

- Rule that specifies conditions when a certain infoType's finding details should be adjusted.
- Version: v2

### `GooglePrivacyDlpV2AllInfoTypes`

- Apply transformation to all findings.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2AllMessages`

- If set, indicates that the finding applies to all messages in the conversation.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2AllOtherBigQueryTables`

- Catch-all for all other tables not specified by other filters. Should always be last, except for single-table configurations, which will only have a TableReference target.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2AllOtherDatabaseResources`

- Match database resources not covered by any other filter.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2AllOtherResources`

- Match discovery resources not covered by any other filter.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2AllText`

- Apply to all text.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2AmazonS3Bucket`

- Amazon S3 bucket.
- Version: v2

### `GooglePrivacyDlpV2AmazonS3BucketConditions`

- Amazon S3 bucket conditions.
- Version: v2

### `GooglePrivacyDlpV2AmazonS3BucketRegex`

- Amazon S3 bucket regex.
- Version: v2

### `GooglePrivacyDlpV2AnalyzeDataSourceRiskDetails`

- Result of a risk analysis operation request.
- Version: v2

### `GooglePrivacyDlpV2AuxiliaryTable`

- An auxiliary table contains statistical information on the relative frequency of different quasi-identifiers values. It has one or several quasi-identifiers columns, and one column that indicates the relative frequency of each quasi-identifier tuple. If a tuple is present in the data but not in the auxiliary table, the corresponding relative frequency is assumed to be zero (and thus, the tuple is highly reidentifiable).
- Version: v2

### `GooglePrivacyDlpV2AwsAccount`

- AWS account.
- Version: v2

### `GooglePrivacyDlpV2AwsAccountRegex`

- AWS account regex.
- Version: v2

### `GooglePrivacyDlpV2AwsDiscoveryStartingLocation`

- The AWS starting location for discovery.
- Version: v2

### `GooglePrivacyDlpV2BatchContentItem`

- Represents a batch of content to inspect or redact.
- Version: v2

### `GooglePrivacyDlpV2BatchContentLocation`

- Location within a batch of content.
- Version: v2

### `GooglePrivacyDlpV2BigQueryDiscoveryTarget`

- Target used to match against for discovery with BigQuery tables
- Version: v2

### `GooglePrivacyDlpV2BigQueryField`

- Message defining a field of a BigQuery table.
- Version: v2

### `GooglePrivacyDlpV2BigQueryKey`

- Row key for identifying a record in BigQuery table.
- Version: v2

### `GooglePrivacyDlpV2BigQueryOptions`

- Options defining BigQuery table and row identifiers.
- Version: v2

### `GooglePrivacyDlpV2BigQueryRegex`

- A pattern to match against one or more tables, datasets, or projects that contain BigQuery tables. At least one pattern must be specified. Regular expressions use RE2 syntax (https://github.com/google/re2/wiki/Syntax); a guide can be found under the google/re2 repository on GitHub.
- Version: v2

### `GooglePrivacyDlpV2BigQueryRegexes`

- A collection of regular expressions to determine what tables to match against.
- Version: v2

### `GooglePrivacyDlpV2BigQueryTable`

- Message defining the location of a BigQuery table. A table is uniquely identified by its project_id, dataset_id, and table_name. Within a query a table is often referenced with a string in the format of: `:.` or `..`.
- Version: v2

### `GooglePrivacyDlpV2BigQueryTableCollection`

- Specifies a collection of BigQuery tables. Used for Discovery.
- Version: v2

### `GooglePrivacyDlpV2BigQueryTableTypes`

- The types of BigQuery tables supported by Cloud DLP.
- Version: v2

### `GooglePrivacyDlpV2BoundingBox`

- Bounding box encompassing detected text within an image. Coordinates are in pixels and strictly within the image or frame bounds.
- Version: v2

### `GooglePrivacyDlpV2Bucket`

- Bucket is represented as a range, along with replacement values.
- Version: v2

### `GooglePrivacyDlpV2BucketingConfig`

- Generalization function that buckets values based on ranges. The ranges and replacement values are dynamically provided by the user for custom behavior, such as 1-30 -> LOW, 31-65 -> MEDIUM, 66-100 -> HIGH. This can be used on data of type: number, long, string, timestamp. If the bound `Value` type differs from the type of data being transformed, we will first attempt converting the type of the data to be transformed to match the type of the bound before comparing. See https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-bucketing to learn more.
- Version: v2

### `GooglePrivacyDlpV2ByteContentItem`

- Container for bytes to inspect or redact.
- Version: v2

### `GooglePrivacyDlpV2CancelDlpJobRequest`

- The request message for canceling a DLP job.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2CategoricalStatsConfig`

- Compute numerical stats over an individual column, including number of distinct values and value count distribution.
- Version: v2

### `GooglePrivacyDlpV2CategoricalStatsHistogramBucket`

- Histogram of value frequencies in the column.
- Version: v2

### `GooglePrivacyDlpV2CategoricalStatsResult`

- Result of the categorical stats computation.
- Version: v2

### `GooglePrivacyDlpV2CharacterMaskConfig`

- Partially mask a string by replacing a given number of characters with a fixed character. Masking can start from the beginning or end of the string. This can be used on data of any type (numbers, longs, and so on) and when de-identifying structured data we'll attempt to preserve the original data's type. (This allows you to take a long like 123 and modify it to a string like \*\*3.
- Version: v2

### `GooglePrivacyDlpV2CharsToIgnore`

- Characters to skip when doing deidentification of a value. These will be left alone and skipped.
- Version: v2

### `GooglePrivacyDlpV2CloudSqlDiscoveryTarget`

- Target used to match against for discovery with Cloud SQL tables.
- Version: v2

### `GooglePrivacyDlpV2CloudSqlIamCredential`

- Use IAM authentication to connect. This requires the Cloud SQL IAM feature to be enabled on the instance, which is not the default for Cloud SQL. See https://docs.cloud.google.com/sql/docs/postgres/authentication and https://docs.cloud.google.com/sql/docs/mysql/authentication.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2CloudSqlProperties`

- Cloud SQL connection properties.
- Version: v2

### `GooglePrivacyDlpV2CloudStorageDiscoveryTarget`

- Target used to match against for discovery with Cloud Storage buckets.
- Version: v2

### `GooglePrivacyDlpV2CloudStorageFileSet`

- Message representing a set of files in Cloud Storage.
- Version: v2

### `GooglePrivacyDlpV2CloudStorageOptions`

- Options defining a file or a set of files within a Cloud Storage bucket.
- Version: v2

### `GooglePrivacyDlpV2CloudStoragePath`

- Message representing a single file or path in Cloud Storage.
- Version: v2

### `GooglePrivacyDlpV2CloudStorageRegex`

- A pattern to match against one or more file stores. At least one pattern must be specified. Regular expressions use RE2 syntax (https://github.com/google/re2/wiki/Syntax); a guide can be found under the google/re2 repository on GitHub.
- Version: v2

### `GooglePrivacyDlpV2CloudStorageRegexFileSet`

- Message representing a set of files in a Cloud Storage bucket. Regular expressions are used to allow fine-grained control over which files in the bucket to include. Included files are those that match at least one item in `include_regex` and do not match any items in `exclude_regex`. Note that a file that matches items from both lists will \_not\_ be included. For a match to occur, the entire file path (i.e., everything in the url after the bucket name) must match the regular expression. For example, given the input `{bucket_name: "mybucket", include_regex: ["directory1/.*"], exclude_regex: ["directory1/excluded.*"]}`: \* `gs://mybucket/directory1/myfile` will be included \* `gs://mybucket/directory1/directory2/myfile` will be included (`.*` matches across `/`) \* `gs://mybucket/directory0/directory1/myfile` will \_not\_ be included (the full path doesn't match any items in `include_regex`) \* `gs://mybucket/directory1/excludedfile` will \_not\_ be included (the path matches an item in `exclude_regex`) If `include_regex` is left empty, it will match all files by default (this is equivalent to setting `include_regex: [".*"]`). Some other common use cases: \* `{bucket_name: "mybucket", exclude_regex: [".*\.pdf"]}` will include all files in `mybucket` except for .pdf files \* `{bucket_name: "mybucket", include_regex: ["directory/[^/]+"]}` will include all files directly under `gs://mybucket/directory/`, without matching across `/`
- Version: v2

### `GooglePrivacyDlpV2CloudStorageResourceReference`

- Identifies a single Cloud Storage bucket.
- Version: v2

### `GooglePrivacyDlpV2Color`

- Represents a color in the RGB color space.
- Version: v2

### `GooglePrivacyDlpV2ColumnDataProfile`

- The profile for a scanned column within a table.
- Version: v2

### `GooglePrivacyDlpV2Condition`

- The field type of `value` and `field` do not need to match to be considered equal, but not all comparisons are possible. EQUAL_TO and NOT_EQUAL_TO attempt to compare even with incompatible types, but all other comparisons are invalid with incompatible types. A `value` of type: - `string` can be compared against all other types - `boolean` can only be compared against other booleans - `integer` can be compared against doubles or a string if the string value can be parsed as an integer. - `double` can be compared against integers or a string if the string can be parsed as a double. - `Timestamp` can be compared against strings in RFC 3339 date string format. - `TimeOfDay` can be compared against timestamps and strings in the format of 'HH:mm:ss'. If we fail to compare do to type mismatch, a warning will be given and the condition will evaluate to false.
- Version: v2

### `GooglePrivacyDlpV2Conditions`

- A collection of conditions.
- Version: v2

### `GooglePrivacyDlpV2Connection`

- A data connection to allow the DLP API to profile data in locations that require additional configuration.
- Version: v2

### `GooglePrivacyDlpV2Container`

- Represents a container that may contain DLP findings. Examples of a container include a file, table, or database record.
- Version: v2

### `GooglePrivacyDlpV2ContentItem`

- Type of content to inspect.
- Version: v2

### `GooglePrivacyDlpV2ContentLocation`

- Precise location of the finding within a document, record, image, or metadata container.
- Version: v2

### `GooglePrivacyDlpV2ContentMetadata`

- Metadata on content to be scanned.
- Version: v2

### `GooglePrivacyDlpV2ContentPolicy`

- A policy to apply to content based on its inspection findings.
- Version: v2

### `GooglePrivacyDlpV2Conversation`

- Complete conversation or slice of a conversation. It is assumed that all included messages are contiguous and ordered in chronological order.
- Version: v2

### `GooglePrivacyDlpV2ConversationLocation`

- Location within a conversation.
- Version: v2

### `GooglePrivacyDlpV2ConversationMessage`

- Single message in a conversation.
- Version: v2

### `GooglePrivacyDlpV2CreateConnectionRequest`

- Request message for CreateConnection.
- Version: v2

### `GooglePrivacyDlpV2CreateContentPolicyRequest`

- Request message for CreateContentPolicy.
- Version: v2

### `GooglePrivacyDlpV2CreateDeidentifyTemplateRequest`

- Request message for CreateDeidentifyTemplate.
- Version: v2

### `GooglePrivacyDlpV2CreateDiscoveryConfigRequest`

- Request message for CreateDiscoveryConfig.
- Version: v2

### `GooglePrivacyDlpV2CreateDlpJobRequest`

- Request message for CreateDlpJobRequest. Used to initiate long running jobs such as calculating risk metrics or inspecting Google Cloud Storage.
- Version: v2

### `GooglePrivacyDlpV2CreateInspectTemplateRequest`

- Request message for CreateInspectTemplate.
- Version: v2

### `GooglePrivacyDlpV2CreateJobTriggerRequest`

- Request message for CreateJobTrigger.
- Version: v2

### `GooglePrivacyDlpV2CreateStoredInfoTypeRequest`

- Request message for CreateStoredInfoType.
- Version: v2

### `GooglePrivacyDlpV2CryptoDeterministicConfig`

- Pseudonymization method that generates deterministic encryption for the given input. Outputs a base64 encoded representation of the encrypted output. Uses AES-SIV based on the RFC https://tools.ietf.org/html/rfc5297.
- Version: v2

### `GooglePrivacyDlpV2CryptoHashConfig`

- Pseudonymization method that generates surrogates via cryptographic hashing. Uses SHA-256. The key size must be either 32 or 64 bytes. Outputs a base64 encoded representation of the hashed output (for example, L7k0BHmF1ha5U3NfGykjro4xWi1MPVQPjhMAZbSV9mM=). Currently, only string and integer values can be hashed. See https://docs.cloud.google.com/sensitive-data-protection/docs/pseudonymization to learn more.
- Version: v2

### `GooglePrivacyDlpV2CryptoKey`

- This is a data encryption key (DEK) (as opposed to a key encryption key (KEK) stored by Cloud Key Management Service (Cloud KMS). When using Cloud KMS to wrap or unwrap a DEK, be sure to set an appropriate IAM policy on the KEK to ensure an attacker cannot unwrap the DEK.
- Version: v2

### `GooglePrivacyDlpV2CryptoReplaceFfxFpeConfig`

- Replaces an identifier with a surrogate using Format Preserving Encryption (FPE) with the FFX mode of operation; however when used in the `ReidentifyContent` API method, it serves the opposite function by reversing the surrogate back into the original identifier. The identifier must be encoded as ASCII. For a given crypto key and context, the same identifier will be replaced with the same surrogate. Identifiers must be at least two characters long. In the case that the identifier is the empty string, it will be skipped. See https://docs.cloud.google.com/sensitive-data-protection/docs/pseudonymization to learn more. Note: We recommend using CryptoDeterministicConfig for all use cases which do not require preserving the input alphabet space and size, plus warrant referential integrity. FPE incurs significant latency costs.
- Version: v2

### `GooglePrivacyDlpV2CustomInfoType`

- Custom information type provided by the user. Used to find domain-specific sensitive information configurable to the data in question.
- Version: v2

### `GooglePrivacyDlpV2DataProfileAction`

- A task to execute when a data profile has been generated.
- Version: v2

### `GooglePrivacyDlpV2DataProfileBigQueryRowSchema`

- The schema of data to be saved to the BigQuery table when the `DataProfileAction` is enabled.
- Version: v2

### `GooglePrivacyDlpV2DataProfileConfigSnapshot`

- Snapshot of the configurations used to generate the profile.
- Version: v2

### `GooglePrivacyDlpV2DataProfileFinding`

- Details about a piece of potentially sensitive information that was detected when the data resource was profiled.
- Version: v2

### `GooglePrivacyDlpV2DataProfileFindingLocation`

- Location of a data profile finding within a resource.
- Version: v2

### `GooglePrivacyDlpV2DataProfileFindingRecordLocation`

- Location of a finding within a resource that produces a table data profile.
- Version: v2

### `GooglePrivacyDlpV2DataProfileJobConfig`

- Configuration for setting up a job to scan resources for profile generation. Only one data profile configuration may exist per organization, folder, or project. The generated data profiles are retained according to the data retention policy (https://docs.cloud.google.com/sensitive-data-protection/docs/data-profiles#retention).
- Version: v2

### `GooglePrivacyDlpV2DataProfileLocation`

- The data that will be profiled.
- Version: v2

### `GooglePrivacyDlpV2DataProfilePubSubCondition`

- A condition for determining whether a Pub/Sub should be triggered.
- Version: v2

### `GooglePrivacyDlpV2DataProfilePubSubMessage`

- Pub/Sub topic message for a DataProfileAction.PubSubNotification event. To receive a message of protocol buffer schema type, convert the message data to an object of this proto class.
- Version: v2

### `GooglePrivacyDlpV2DataRiskLevel`

- Score is a summary of all elements in the data profile. A higher number means more risk.
- Version: v2

### `GooglePrivacyDlpV2DataSourceType`

- Message used to identify the type of resource being profiled.
- Version: v2

### `GooglePrivacyDlpV2DatabaseResourceCollection`

- Match database resources using regex filters. Examples of database resources are tables, views, and stored procedures.
- Version: v2

### `GooglePrivacyDlpV2DatabaseResourceReference`

- Identifies a single database resource, like a table within a database.
- Version: v2

### `GooglePrivacyDlpV2DatabaseResourceRegex`

- A pattern to match against one or more database resources. At least one pattern must be specified. Regular expressions use RE2 syntax (https://github.com/google/re2/wiki/Syntax); a guide can be found under the google/re2 repository on GitHub.
- Version: v2

### `GooglePrivacyDlpV2DatabaseResourceRegexes`

- A collection of regular expressions to determine what database resources to match against.
- Version: v2

### `GooglePrivacyDlpV2DatastoreKey`

- Record key for a finding in Cloud Datastore.
- Version: v2

### `GooglePrivacyDlpV2DatastoreOptions`

- Options defining a data set within Google Cloud Datastore.
- Version: v2

### `GooglePrivacyDlpV2DateShiftConfig`

- Shifts dates by random number of days, with option to be consistent for the same context. See https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-date-shifting to learn more.
- Version: v2

### `GooglePrivacyDlpV2DateTime`

- Message for a date time object. e.g. 2018-01-01, 5th August.
- Version: v2

### `GooglePrivacyDlpV2Deidentify`

- Create a de-identified copy of a storage bucket. Only compatible with Cloud Storage buckets. A TransformationDetail will be created for each transformation. Compatible with: Inspection of Cloud Storage
- Version: v2

### `GooglePrivacyDlpV2DeidentifyConfig`

- The configuration that controls how the data will change.
- Version: v2

### `GooglePrivacyDlpV2DeidentifyContentRequest`

- Request to de-identify a ContentItem.
- Version: v2

### `GooglePrivacyDlpV2DeidentifyContentResponse`

- Results of de-identifying a ContentItem.
- Version: v2

### `GooglePrivacyDlpV2DeidentifyDataSourceDetails`

- The results of a Deidentify action from an inspect job.
- Version: v2

### `GooglePrivacyDlpV2DeidentifyDataSourceStats`

- Summary of what was modified during a transformation.
- Version: v2

### `GooglePrivacyDlpV2DeidentifyTemplate`

- DeidentifyTemplates contains instructions on how to de-identify content. See https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-templates to learn more.
- Version: v2

### `GooglePrivacyDlpV2DeltaPresenceEstimationConfig`

- δ-presence metric, used to estimate how likely it is for an attacker to figure out that one given individual appears in a de-identified dataset. Similarly to the k-map metric, we cannot compute δ-presence exactly without knowing the attack dataset, so we use a statistical model instead.
- Version: v2

### `GooglePrivacyDlpV2DeltaPresenceEstimationHistogramBucket`

- A DeltaPresenceEstimationHistogramBucket message with the following values: min_probability: 0.1 max_probability: 0.2 frequency: 42 means that there are 42 records for which δ is in \[0.1, 0.2). An important particular case is when min_probability = max_probability = 1: then, every individual who shares this quasi-identifier combination is in the dataset.
- Version: v2

### `GooglePrivacyDlpV2DeltaPresenceEstimationQuasiIdValues`

- A tuple of values for the quasi-identifier columns.
- Version: v2

### `GooglePrivacyDlpV2DeltaPresenceEstimationResult`

- Result of the δ-presence computation. Note that these results are an estimation, not exact values.
- Version: v2

### `GooglePrivacyDlpV2DetectionRule`

- Deprecated; use `InspectionRuleSet` instead. Rule for modifying a `CustomInfoType` to alter behavior under certain circumstances, depending on the specific details of the rule. Not supported for the `surrogate_type` custom infoType.
- Version: v2

### `GooglePrivacyDlpV2Dictionary`

- Custom information type based on a dictionary of words or phrases. This can be used to match sensitive information specific to the data, such as a list of employee IDs or job titles. Dictionary words are case-insensitive and all characters other than letters and digits in the unicode Basic Multilingual Plane (https://en.wikipedia.org/wiki/Plane\_%28Unicode%29#Basic_Multilingual_Plane) will be replaced with whitespace when scanning for matches, so the dictionary phrase "Sam Johnson" will match all three phrases "sam johnson", "Sam, Johnson", and "Sam (Johnson)". Additionally, the characters surrounding any match must be of a different type than the adjacent characters within the word, so letters must be next to non-letters and digits next to non-digits. For example, the dictionary word "jen" will match the first three letters of the text "jen123" but will return no matches for "jennifer". Dictionary words containing a large number of characters that are not letters or digits may result in unexpected findings because such characters are treated as whitespace. The limits (https://docs.cloud.google.com/sensitive-data-protection/limits) page contains details about the size limits of dictionaries. For dictionaries that do not fit within these constraints, consider using `LargeCustomDictionaryConfig` in the `StoredInfoType` API.
- Version: v2

### `GooglePrivacyDlpV2Disabled`

- Do not profile the tables.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2DiscoveryBigQueryConditions`

- Requirements that must be true before a table is scanned in discovery for the first time. There is an AND relationship between the top-level attributes. Additionally, minimum conditions with an OR relationship that must be met before Cloud DLP scans a table can be set (like a minimum row count or a minimum table age).
- Version: v2

### `GooglePrivacyDlpV2DiscoveryBigQueryFilter`

- Determines what tables will have profiles generated within an organization or project. Includes the ability to filter by regular expression patterns on project ID, dataset ID, and table ID.
- Version: v2

### `GooglePrivacyDlpV2DiscoveryCloudSqlConditions`

- Requirements that must be true before a table is profiled for the first time.
- Version: v2

### `GooglePrivacyDlpV2DiscoveryCloudSqlFilter`

- Determines what tables will have profiles generated within an organization or project. Includes the ability to filter by regular expression patterns on project ID, location, instance, database, and database resource name.
- Version: v2

### `GooglePrivacyDlpV2DiscoveryCloudSqlGenerationCadence`

- How often existing tables should have their profiles refreshed. New tables are scanned as quickly as possible depending on system capacity.
- Version: v2

### `GooglePrivacyDlpV2DiscoveryCloudStorageConditions`

- Requirements that must be true before a Cloud Storage bucket or object is scanned in discovery for the first time. There is an AND relationship between the top-level attributes.
- Version: v2

### `GooglePrivacyDlpV2DiscoveryCloudStorageFilter`

- Determines which buckets will have profiles generated within an organization or project. Includes the ability to filter by regular expression patterns on project ID and bucket name.
- Version: v2

### `GooglePrivacyDlpV2DiscoveryCloudStorageGenerationCadence`

- How often existing buckets should have their profiles refreshed. New buckets are scanned as quickly as possible depending on system capacity.
- Version: v2

### `GooglePrivacyDlpV2DiscoveryConfig`

- Configuration for discovery to scan resources for profile generation. Only one discovery configuration may exist per organization, folder, or project. The generated data profiles are retained according to the data retention policy (https://docs.cloud.google.com/sensitive-data-protection/docs/data-profiles#retention).
- Version: v2

### `GooglePrivacyDlpV2DiscoveryFileStoreConditions`

- Requirements that must be true before a file store is scanned in discovery for the first time. There is an AND relationship between the top-level attributes.
- Version: v2

### `GooglePrivacyDlpV2DiscoveryGenerationCadence`

- What must take place for a profile to be updated and how frequently it should occur. New tables are scanned as quickly as possible depending on system capacity.
- Version: v2

### `GooglePrivacyDlpV2DiscoveryInspectTemplateModifiedCadence`

- The cadence at which to update data profiles when the inspection rules defined by the `InspectTemplate` change.
- Version: v2

### `GooglePrivacyDlpV2DiscoveryOtherCloudConditions`

- Requirements that must be true before a resource is profiled for the first time.
- Version: v2

### `GooglePrivacyDlpV2DiscoveryOtherCloudFilter`

- Determines which resources from the other cloud will have profiles generated. Includes the ability to filter by resource names.
- Version: v2

### `GooglePrivacyDlpV2DiscoveryOtherCloudGenerationCadence`

- How often existing resources should have their profiles refreshed. New resources are scanned as quickly as possible depending on system capacity.
- Version: v2

### `GooglePrivacyDlpV2DiscoverySchemaModifiedCadence`

- The cadence at which to update data profiles when a schema is modified.
- Version: v2

### `GooglePrivacyDlpV2DiscoveryStartingLocation`

- The location to begin a discovery scan. Denotes an organization ID or folder ID within an organization.
- Version: v2

### `GooglePrivacyDlpV2DiscoveryTableModifiedCadence`

- The cadence at which to update data profiles when a table is modified.
- Version: v2

### `GooglePrivacyDlpV2DiscoveryTarget`

- Target used to match against for Discovery.
- Version: v2

### `GooglePrivacyDlpV2DiscoveryVertexDatasetConditions`

- Requirements that must be true before a dataset is profiled for the first time.
- Version: v2

### `GooglePrivacyDlpV2DiscoveryVertexDatasetFilter`

- Determines what datasets will have profiles generated within an organization or project. Includes the ability to filter by regular expression patterns on project ID or dataset regex.
- Version: v2

### `GooglePrivacyDlpV2DiscoveryVertexDatasetGenerationCadence`

- How often existing datasets should have their profiles refreshed. New datasets are scanned as quickly as possible depending on system capacity.
- Version: v2

### `GooglePrivacyDlpV2DlpJob`

- Combines all of the information about a DLP job.
- Version: v2

### `GooglePrivacyDlpV2DocumentFallbackLocation`

- Configure document processing to fall back to any of the following processing options if document processing is unavailable in the original request location.
- Version: v2

### `GooglePrivacyDlpV2DocumentLocation`

- Location of a finding within a document.
- Version: v2

### `GooglePrivacyDlpV2Domain`

- A domain represents a thematic category that a data profile can fall under.
- Version: v2

### `GooglePrivacyDlpV2Encloses`

- Defines a condition where one bounding box encloses another.
- Version: v2
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GooglePrivacyDlpV2EntityId`

- An entity in a dataset is a field or set of fields that correspond to a single person. For example, in medical records the `EntityId` might be a patient identifier, or for financial records it might be an account identifier. This message is used when generalizations or analysis must take into account that multiple rows correspond to the same entity.
- Version: v2

### `GooglePrivacyDlpV2Error`

- Details information about an error encountered during job execution or the results of an unsuccessful activation of the JobTrigger.
- Version: v2

### `GooglePrivacyDlpV2ExcludeByHotword`

- The rule to exclude findings based on a hotword. For record inspection of tables, column names are considered hotwords. An example of this is to exclude a finding if it belongs to a BigQuery column that matches a specific pattern.
- Version: v2

### `GooglePrivacyDlpV2ExcludeByImageFindings`

- The rule to exclude image findings based on spatial relationships with other image findings. For example, exclude an image finding if it overlaps with another image finding. This rule is silently ignored if the content being inspected is not an image.
- Version: v2

### `GooglePrivacyDlpV2ExcludeInfoTypes`

- List of excluded infoTypes.
- Version: v2

### `GooglePrivacyDlpV2ExclusionRule`

- The rule that specifies conditions when findings of infoTypes specified in `InspectionRuleSet` are removed from results.
- Version: v2

### `GooglePrivacyDlpV2Export`

- If set, the detailed data profiles will be persisted to the location of your choice whenever updated.
- Version: v2

### `GooglePrivacyDlpV2Expressions`

- An expression, consisting of an operator and conditions.
- Version: v2

### `GooglePrivacyDlpV2FieldId`

- General identifier of a data field in a storage service.
- Version: v2

### `GooglePrivacyDlpV2FieldTransformation`

- The transformation to apply to the field.
- Version: v2

### `GooglePrivacyDlpV2FileClusterSummary`

- The file cluster summary.
- Version: v2

### `GooglePrivacyDlpV2FileClusterType`

- Message used to identify file cluster type being profiled.
- Version: v2

### `GooglePrivacyDlpV2FileExtensionInfo`

- Information regarding the discovered file extension.
- Version: v2

### Shape of `GooglePrivacyDlpV2Action`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "deidentify": "GooglePrivacyDlpV2Deidentify",
  "jobNotificationEmails": "GooglePrivacyDlpV2JobNotificationEmails",
  "pubSub": "GooglePrivacyDlpV2PublishToPubSub",
  "publishFindingsToCloudDataCatalog": "GooglePrivacyDlpV2PublishFindingsToCloudDataCatalog",
  "publishFindingsToDataplexCatalog": "GooglePrivacyDlpV2PublishFindingsToDataplexCatalog",
  "publishSummaryToCscc": "GooglePrivacyDlpV2PublishSummaryToCscc",
  "publishToStackdriver": "GooglePrivacyDlpV2PublishToStackdriver",
  "saveFindings": "GooglePrivacyDlpV2SaveFindings"
}
```

### Example `GooglePrivacyDlpV2Action` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). Deprecated fields are left out (`publishFindingsToCloudDataCatalog`; see the table and Notes).

```json
{
  "deidentify": {},
  "jobNotificationEmails": {},
  "pubSub": {},
  "publishFindingsToDataplexCatalog": {},
  "publishSummaryToCscc": {},
  "publishToStackdriver": {},
  "saveFindings": {}
}
```

## Options / Props

### `GooglePrivacyDlpV2Action` fields

| Field | Type | Description |
|---|---|---|
| `deidentify` | GooglePrivacyDlpV2Deidentify | Create a de-identified copy of the input data. |
| `jobNotificationEmails` | GooglePrivacyDlpV2JobNotificationEmails | Sends an email when the job completes. The email goes to IAM project owners and technical Essential Contacts (https://docs.cloud.google.com/resource-manager/docs/managing-notification-contacts). |
| `pubSub` | GooglePrivacyDlpV2PublishToPubSub | Publish a notification to a Pub/Sub topic. |
| `publishFindingsToCloudDataCatalog` | GooglePrivacyDlpV2PublishFindingsToCloudDataCatalog | Deprecated because Data Catalog is being turned down. Use publish_findings_to_dataplex_catalog to publish findings to Dataplex Universal Catalog. REST JSON field name of the replacement (a separate field with its own type; see its row): `publishFindingsToDataplexCatalog` (`publish_findings_to_dataplex_catalog` in the description). |
| `publishFindingsToDataplexCatalog` | GooglePrivacyDlpV2PublishFindingsToDataplexCatalog | Publish findings as an aspect to Dataplex Universal Catalog. |
| `publishSummaryToCscc` | GooglePrivacyDlpV2PublishSummaryToCscc | Publish summary to Cloud Security Command Center (Alpha). |
| `publishToStackdriver` | GooglePrivacyDlpV2PublishToStackdriver | Enable Stackdriver metric dlp.googleapis.com/finding_count. |
| `saveFindings` | GooglePrivacyDlpV2SaveFindings | Save resulting findings in a provided location. |

### `GooglePrivacyDlpV2ActionDetails` fields

| Field | Type | Description |
|---|---|---|
| `deidentifyDetails` | GooglePrivacyDlpV2DeidentifyDataSourceDetails | Outcome of a de-identification action. |

### `GooglePrivacyDlpV2AdjustByImageFindings` fields

| Field | Type | Description |
|---|---|---|
| `imageContainmentType` | GooglePrivacyDlpV2ImageContainmentType | Specifies the required spatial relationship between the bounding boxes of the target finding and the context infoType findings. |
| `infoTypes` | `array<GooglePrivacyDlpV2InfoType>` | A list of image-supported infoTypes—excluding document infoTypes (https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference#documents)—to be used as context for the adjustment rule. Sensitive Data Protection adjusts the likelihood of an image finding if its bounding box has the specified spatial relationship (defined by `image_containment_type`) with a finding of an infoType in this list. For example, you can create a rule to adjust the likelihood of a `US_PASSPORT` finding if it is enclosed by a finding of `OBJECT_TYPE/PERSON/PASSPORT`. To configure this, set `US_PASSPORT` in `InspectionRuleSet.info_types`. Add an `adjustment_rule` with an `adjust_by_image_findings.info_types` that contains `OBJECT_TYPE/PERSON/PASSPORT` and `image_containment_type` set to `encloses`. In this case, the likelihood of the `US_PASSPORT` finding is adjusted, but the likelihood of the `OBJECT_TYPE/PERSON/PASSPORT` finding is not. |
| `minLikelihood` | string enum | Required. Minimum likelihood of the `adjust_by_image_findings.info_types` finding. If the likelihood is lower than this value, Sensitive Data Protection doesn't adjust the likelihood of the `InspectionRuleSet.info_types` finding. Values: `LIKELIHOOD_UNSPECIFIED`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |

### `GooglePrivacyDlpV2AdjustByMatchingInfoTypes` fields

| Field | Type | Description |
|---|---|---|
| `infoTypes` | `array<GooglePrivacyDlpV2InfoType>` | Sensitive Data Protection adjusts the likelihood of a finding if that finding also matches one of these infoTypes. For example, you can create a rule to adjust the likelihood of a `PHONE_NUMBER` finding if the string is found within a document that is classified as `DOCUMENT_TYPE/HR/RESUME`. To configure this, set `PHONE_NUMBER` in `InspectionRuleSet.info_types`. Add an `adjustment_rule` with an `adjust_by_matching_info_types.info_types` that contains `DOCUMENT_TYPE/HR/RESUME`. In this case, the likelihood of the `PHONE_NUMBER` finding is adjusted, but the likelihood of the `DOCUMENT_TYPE/HR/RESUME` finding is not. |
| `matchingType` | string enum | How the adjustment rule is applied. Only `MATCHING_TYPE_PARTIAL_MATCH` is supported: - Partial match: adjusts the findings of infoTypes specified in the inspection rule when they have a nonempty intersection with a finding of an infoType specified in this adjustment rule. Values: `MATCHING_TYPE_UNSPECIFIED`, `MATCHING_TYPE_FULL_MATCH`, `MATCHING_TYPE_PARTIAL_MATCH`, `MATCHING_TYPE_INVERSE_MATCH`, `MATCHING_TYPE_RULE_SPECIFIC`. |
| `minLikelihood` | string enum | Required. Minimum likelihood of the `adjust_by_matching_info_types.info_types` finding. If the likelihood is lower than this value, Sensitive Data Protection doesn't adjust the likelihood of the `InspectionRuleSet.info_types` finding. Values: `LIKELIHOOD_UNSPECIFIED`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |

### `GooglePrivacyDlpV2AdjustmentRule` fields

| Field | Type | Description |
|---|---|---|
| `adjustByImageFindings` | GooglePrivacyDlpV2AdjustByImageFindings | AdjustmentRule condition for image findings. |
| `adjustByMatchingInfoTypes` | GooglePrivacyDlpV2AdjustByMatchingInfoTypes | Set of infoTypes for which findings would affect this rule. |
| `likelihoodAdjustment` | GooglePrivacyDlpV2LikelihoodAdjustment | Likelihood adjustment to apply to the infoType. |

### `GooglePrivacyDlpV2AmazonS3Bucket` fields

| Field | Type | Description |
|---|---|---|
| `awsAccount` | GooglePrivacyDlpV2AwsAccount | The AWS account. |
| `bucketName` | string | Required. The bucket name. |

### `GooglePrivacyDlpV2AmazonS3BucketConditions` fields

| Field | Type | Description |
|---|---|---|
| `bucketTypes` | `array<string enum>` | Optional. Bucket types that should be profiled. Optional. Defaults to TYPE_ALL_SUPPORTED if unspecified. Values: `TYPE_UNSPECIFIED`, `TYPE_ALL_SUPPORTED`, `TYPE_GENERAL_PURPOSE`. |
| `objectStorageClasses` | `array<string enum>` | Optional. Object classes that should be profiled. Optional. Defaults to ALL_SUPPORTED_CLASSES if unspecified. Values: `UNSPECIFIED`, `ALL_SUPPORTED_CLASSES`, `STANDARD`, `STANDARD_INFREQUENT_ACCESS`, `GLACIER_INSTANT_RETRIEVAL`, `INTELLIGENT_TIERING`. |

### `GooglePrivacyDlpV2AmazonS3BucketRegex` fields

| Field | Type | Description |
|---|---|---|
| `awsAccountRegex` | GooglePrivacyDlpV2AwsAccountRegex | The AWS account regex. |
| `bucketNameRegex` | string | Optional. Regex to test the bucket name against. If empty, all buckets match. |

### `GooglePrivacyDlpV2AnalyzeDataSourceRiskDetails` fields

| Field | Type | Description |
|---|---|---|
| `categoricalStatsResult` | GooglePrivacyDlpV2CategoricalStatsResult | Output only. Categorical stats result |
| `deltaPresenceEstimationResult` | GooglePrivacyDlpV2DeltaPresenceEstimationResult | Output only. Delta-presence result |
| `kAnonymityResult` | GooglePrivacyDlpV2KAnonymityResult | Output only. K-anonymity result |
| `kMapEstimationResult` | GooglePrivacyDlpV2KMapEstimationResult | Output only. K-map result |
| `lDiversityResult` | GooglePrivacyDlpV2LDiversityResult | Output only. L-divesity result |
| `numericalStatsResult` | GooglePrivacyDlpV2NumericalStatsResult | Output only. Numerical stats result |
| `requestedOptions` | GooglePrivacyDlpV2RequestedRiskAnalysisOptions | The configuration used for this job. |
| `requestedPrivacyMetric` | GooglePrivacyDlpV2PrivacyMetric | Privacy metric to compute. |
| `requestedSourceTable` | GooglePrivacyDlpV2BigQueryTable | Input dataset to compute metrics over. |

### `GooglePrivacyDlpV2AuxiliaryTable` fields

| Field | Type | Description |
|---|---|---|
| `quasiIds` | `array<GooglePrivacyDlpV2QuasiIdField>` | Required. Quasi-identifier columns. |
| `relativeFrequency` | GooglePrivacyDlpV2FieldId | Required. The relative frequency column must contain a floating-point number between 0 and 1 (inclusive). Null values are assumed to be zero. |
| `table` | GooglePrivacyDlpV2BigQueryTable | Required. Auxiliary table location. |

### `GooglePrivacyDlpV2AwsAccount` fields

| Field | Type | Description |
|---|---|---|
| `accountId` | string | Required. AWS account ID. |

### `GooglePrivacyDlpV2AwsAccountRegex` fields

| Field | Type | Description |
|---|---|---|
| `accountIdRegex` | string | Optional. Regex to test the AWS account ID against. If empty, all accounts match. |

### `GooglePrivacyDlpV2AwsDiscoveryStartingLocation` fields

| Field | Type | Description |
|---|---|---|
| `accountId` | string | The AWS account ID that this discovery config applies to. Within an AWS organization, you can find the AWS account ID inside an AWS account ARN. Example: arn:{partition}:organizations::{management_account_id}:account/{org_id}/{account_id} |
| `allAssetInventoryAssets` | boolean | All AWS assets stored in Asset Inventory that didn't match other AWS discovery configs. |

### `GooglePrivacyDlpV2BatchContentItem` fields

| Field | Type | Description |
|---|---|---|
| `stringValueBatch` | GooglePrivacyDlpV2StringValueBatch | Optional. Represents a batch of string values to inspect or redact. |

### `GooglePrivacyDlpV2BatchContentLocation` fields

| Field | Type | Description |
|---|---|---|
| `itemIndex` | integer (int32) | Matches an index of a batch item in the batch provided in the request. |

### `GooglePrivacyDlpV2BigQueryDiscoveryTarget` fields

| Field | Type | Description |
|---|---|---|
| `cadence` | GooglePrivacyDlpV2DiscoveryGenerationCadence | How often and when to update profiles. New tables that match both the filter and conditions are scanned as quickly as possible depending on system capacity. |
| `conditions` | GooglePrivacyDlpV2DiscoveryBigQueryConditions | In addition to matching the filter, these conditions must be true before a profile is generated. |
| `disabled` | GooglePrivacyDlpV2Disabled | Tables that match this filter will not have profiles created. |
| `filter` | GooglePrivacyDlpV2DiscoveryBigQueryFilter | Required. The tables the discovery cadence applies to. The first target with a matching filter will be the one to apply to a table. |

### `GooglePrivacyDlpV2BigQueryField` fields

| Field | Type | Description |
|---|---|---|
| `field` | GooglePrivacyDlpV2FieldId | Designated field in the BigQuery table. |
| `table` | GooglePrivacyDlpV2BigQueryTable | Source table of the field. |

### `GooglePrivacyDlpV2BigQueryKey` fields

| Field | Type | Description |
|---|---|---|
| `rowNumber` | string (int64) | Row number inferred at the time the table was scanned. This value is nondeterministic, cannot be queried, and may be null for inspection jobs. To locate findings within a table, specify `inspect_job.storage_config.big_query_options.identifying_fields` in `CreateDlpJobRequest`. |
| `tableReference` | GooglePrivacyDlpV2BigQueryTable | Complete BigQuery table reference. |

### `GooglePrivacyDlpV2BigQueryOptions` fields

| Field | Type | Description |
|---|---|---|
| `excludedFields` | `array<GooglePrivacyDlpV2FieldId>` | References to fields excluded from scanning. This allows you to skip inspection of entire columns which you know have no findings. When inspecting a table, we recommend that you inspect all columns. Otherwise, findings might be affected because hints from excluded columns will not be used. |
| `identifyingFields` | `array<GooglePrivacyDlpV2FieldId>` | Table fields that may uniquely identify a row within the table. When `actions.saveFindings.outputConfig.table` is specified, the values of columns specified here are available in the output table under `location.content_locations.record_location.record_key.id_values`. Nested fields such as `person.birthdate.year` are allowed. |
| `includedFields` | `array<GooglePrivacyDlpV2FieldId>` | Limit scanning only to these fields. When inspecting a table, we recommend that you inspect all columns. Otherwise, findings might be affected because hints from excluded columns will not be used. |
| `rowsLimit` | string (int64) | Max number of rows to scan. If the table has more rows than this value, the rest of the rows are omitted. If not set, or if set to 0, all rows will be scanned. Only one of rows_limit and rows_limit_percent can be specified. Cannot be used in conjunction with TimespanConfig. |
| `rowsLimitPercent` | integer (int32) | Max percentage of rows to scan. The rest are omitted. The number of rows scanned is rounded down. Must be between 0 and 100, inclusively. Both 0 and 100 means no limit. Defaults to 0. Only one of rows_limit and rows_limit_percent can be specified. Cannot be used in conjunction with TimespanConfig. Caution: A known issue (https://docs.cloud.google.com/sensitive-data-protection/docs/known-issues#bq-sampling) is causing the `rowsLimitPercent` field to behave unexpectedly. We recommend using `rowsLimit` instead. |
| `sampleMethod` | string enum | How to sample the data. Values: `SAMPLE_METHOD_UNSPECIFIED`, `TOP`, `RANDOM_START`. |
| `tableReference` | GooglePrivacyDlpV2BigQueryTable | Complete BigQuery table reference. |

### `GooglePrivacyDlpV2BigQueryRegex` fields

| Field | Type | Description |
|---|---|---|
| `datasetIdRegex` | string | If unset, this property matches all datasets. |
| `projectIdRegex` | string | For organizations, if unset, will match all projects. Has no effect for data profile configurations created within a project. |
| `tableIdRegex` | string | If unset, this property matches all tables. |

### `GooglePrivacyDlpV2BigQueryRegexes` fields

| Field | Type | Description |
|---|---|---|
| `patterns` | `array<GooglePrivacyDlpV2BigQueryRegex>` | A single BigQuery regular expression pattern to match against one or more tables, datasets, or projects that contain BigQuery tables. |

### `GooglePrivacyDlpV2BigQueryTable` fields

| Field | Type | Description |
|---|---|---|
| `datasetId` | string | Dataset ID of the table. |
| `projectId` | string | The Google Cloud project ID of the project containing the table. If omitted, project ID is inferred from the API call. |
| `tableId` | string | Name of the table. |

### `GooglePrivacyDlpV2BigQueryTableCollection` fields

| Field | Type | Description |
|---|---|---|
| `includeRegexes` | GooglePrivacyDlpV2BigQueryRegexes | A collection of regular expressions to match a BigQuery table against. |

### `GooglePrivacyDlpV2BigQueryTableTypes` fields

| Field | Type | Description |
|---|---|---|
| `types` | `array<string enum>` | A set of BigQuery table types. Values: `BIG_QUERY_TABLE_TYPE_UNSPECIFIED`, `BIG_QUERY_TABLE_TYPE_TABLE`, `BIG_QUERY_TABLE_TYPE_EXTERNAL_BIG_LAKE`, `BIG_QUERY_TABLE_TYPE_SNAPSHOT`. |

### `GooglePrivacyDlpV2BoundingBox` fields

| Field | Type | Description |
|---|---|---|
| `height` | integer (int32) | Height of the bounding box in pixels. |
| `left` | integer (int32) | Left coordinate of the bounding box. (0,0) is upper left. |
| `top` | integer (int32) | Top coordinate of the bounding box. (0,0) is upper left. |
| `width` | integer (int32) | Width of the bounding box in pixels. |

### `GooglePrivacyDlpV2Bucket` fields

| Field | Type | Description |
|---|---|---|
| `max` | GooglePrivacyDlpV2Value | Upper bound of the range, exclusive; type must match min. |
| `min` | GooglePrivacyDlpV2Value | Lower bound of the range, inclusive. Type should be the same as max if used. |
| `replacementValue` | GooglePrivacyDlpV2Value | Required. Replacement value for this bucket. |

### `GooglePrivacyDlpV2BucketingConfig` fields

| Field | Type | Description |
|---|---|---|
| `buckets` | `array<GooglePrivacyDlpV2Bucket>` | Set of buckets. Ranges must be non-overlapping. |

### `GooglePrivacyDlpV2ByteContentItem` fields

| Field | Type | Description |
|---|---|---|
| `data` | string (byte) | Content data to inspect or redact. |
| `type` | string enum | The type of data stored in the bytes string. Default will be TEXT_UTF8. Values: `BYTES_TYPE_UNSPECIFIED`, `IMAGE`, `IMAGE_JPEG`, `IMAGE_BMP`, `IMAGE_PNG`, `IMAGE_SVG`, `TEXT_UTF8`, `WORD_DOCUMENT`, `PDF`, `POWERPOINT_DOCUMENT`, `EXCEL_DOCUMENT`, `AVRO`, `CSV`, `TSV`, `AUDIO`, `VIDEO`, `EXECUTABLE`, `AI_MODEL`, `IMAGE_TIFF`. |

### `GooglePrivacyDlpV2CategoricalStatsConfig` fields

| Field | Type | Description |
|---|---|---|
| `field` | GooglePrivacyDlpV2FieldId | Field to compute categorical stats on. All column types are supported except for arrays and structs. However, it may be more informative to use NumericalStats when the field type is supported, depending on the data. |

### `GooglePrivacyDlpV2CategoricalStatsHistogramBucket` fields

| Field | Type | Description |
|---|---|---|
| `bucketSize` | string (int64) | Total number of values in this bucket. |
| `bucketValueCount` | string (int64) | Total number of distinct values in this bucket. |
| `bucketValues` | `array<GooglePrivacyDlpV2ValueFrequency>` | Sample of value frequencies in this bucket. The total number of values returned per bucket is capped at 20. |
| `valueFrequencyLowerBound` | string (int64) | Lower bound on the value frequency of the values in this bucket. |
| `valueFrequencyUpperBound` | string (int64) | Upper bound on the value frequency of the values in this bucket. |

### `GooglePrivacyDlpV2CategoricalStatsResult` fields

| Field | Type | Description |
|---|---|---|
| `valueFrequencyHistogramBuckets` | `array<GooglePrivacyDlpV2CategoricalStatsHistogramBucket>` | Histogram of value frequencies in the column. |

### `GooglePrivacyDlpV2CharacterMaskConfig` fields

| Field | Type | Description |
|---|---|---|
| `charactersToIgnore` | `array<GooglePrivacyDlpV2CharsToIgnore>` | When masking a string, items in this list will be skipped when replacing characters. For example, if the input string is `555-555-5555` and you instruct Cloud DLP to skip `-` and mask 5 characters with `*`, Cloud DLP returns `***-**5-5555`. |
| `maskingCharacter` | string | Character to use to mask the sensitive values—for example, `*` for an alphabetic string such as a name, or `0` for a numeric string such as ZIP code or credit card number. This string must have a length of 1. If not supplied, this value defaults to `*` for strings, and `0` for digits. |
| `numberToMask` | integer (int32) | Number of characters to mask. If not set, all matching chars will be masked. Skipped characters do not count towards this tally. If `number_to_mask` is negative, this denotes inverse masking. Cloud DLP masks all but a number of characters. For example, suppose you have the following values: - `masking_character` is `*` - `number_to_mask` is `-4` - `reverse_order` is `false` - `CharsToIgnore` includes `-` - Input string is `1234-5678-9012-3456` The resulting de-identified string is `****-****-****-3456`. Cloud DLP masks all but the last four characters. If `reverse_order` is `true`, all but the first four characters are masked as `1234-****-****-****`. |
| `reverseOrder` | boolean | Mask characters in reverse order. For example, if `masking_character` is `0`, `number_to_mask` is `14`, and `reverse_order` is `false`, then the input string `1234-5678-9012-3456` is masked as `00000000000000-3456`. If `masking_character` is `*`, `number_to_mask` is `3`, and `reverse_order` is `true`, then the string `12345` is masked as `12***`. |

### `GooglePrivacyDlpV2CharsToIgnore` fields

| Field | Type | Description |
|---|---|---|
| `charactersToSkip` | string | Characters to not transform when masking. |
| `commonCharactersToIgnore` | string enum | Common characters to not transform when masking. Useful to avoid removing punctuation. Values: `COMMON_CHARS_TO_IGNORE_UNSPECIFIED`, `NUMERIC`, `ALPHA_UPPER_CASE`, `ALPHA_LOWER_CASE`, `PUNCTUATION`, `WHITESPACE`. |

### `GooglePrivacyDlpV2CloudSqlDiscoveryTarget` fields

| Field | Type | Description |
|---|---|---|
| `conditions` | GooglePrivacyDlpV2DiscoveryCloudSqlConditions | In addition to matching the filter, these conditions must be true before a profile is generated. |
| `disabled` | GooglePrivacyDlpV2Disabled | Disable profiling for database resources that match this filter. |
| `filter` | GooglePrivacyDlpV2DiscoveryCloudSqlFilter | Required. The tables the discovery cadence applies to. The first target with a matching filter will be the one to apply to a table. |
| `generationCadence` | GooglePrivacyDlpV2DiscoveryCloudSqlGenerationCadence | How often and when to update profiles. New tables that match both the filter and conditions are scanned as quickly as possible depending on system capacity. |

### `GooglePrivacyDlpV2CloudSqlProperties` fields

| Field | Type | Description |
|---|---|---|
| `cloudSqlIam` | GooglePrivacyDlpV2CloudSqlIamCredential | Built-in IAM authentication (must be configured in Cloud SQL). |
| `connectionName` | string | Optional. Immutable. The Cloud SQL instance for which the connection is defined. Only one connection per instance is allowed. This can only be set at creation time, and cannot be updated. It is an error to use a connection_name from different project or region than the one that holds the connection. For example, a Connection resource for Cloud SQL connection_name `project-id:us-central1:sql-instance` must be created under the parent `projects/project-id/locations/us-central1` |
| `databaseEngine` | string enum | Required. The database engine used by the Cloud SQL instance that this connection configures. Values: `DATABASE_ENGINE_UNKNOWN`, `DATABASE_ENGINE_MYSQL`, `DATABASE_ENGINE_POSTGRES`. |
| `maxConnections` | integer (int32) | Required. The DLP API will limit its connections to max_connections. Must be 2 or greater. |
| `usernamePassword` | GooglePrivacyDlpV2SecretManagerCredential | A username and password stored in Secret Manager. |

### `GooglePrivacyDlpV2CloudStorageDiscoveryTarget` fields

| Field | Type | Description |
|---|---|---|
| `conditions` | GooglePrivacyDlpV2DiscoveryFileStoreConditions | Optional. In addition to matching the filter, these conditions must be true before a profile is generated. |
| `disabled` | GooglePrivacyDlpV2Disabled | Optional. Disable profiling for buckets that match this filter. |
| `filter` | GooglePrivacyDlpV2DiscoveryCloudStorageFilter | Required. The buckets the generation_cadence applies to. The first target with a matching filter will be the one to apply to a bucket. |
| `generationCadence` | GooglePrivacyDlpV2DiscoveryCloudStorageGenerationCadence | Optional. How often and when to update profiles. New buckets that match both the filter and conditions are scanned as quickly as possible depending on system capacity. |

### `GooglePrivacyDlpV2CloudStorageFileSet` fields

| Field | Type | Description |
|---|---|---|
| `url` | string | The url, in the format `gs://<bucket>/<path>`. Trailing wildcard in the path is allowed. |

### `GooglePrivacyDlpV2CloudStorageOptions` fields

| Field | Type | Description |
|---|---|---|
| `bytesLimitPerFile` | string (int64) | Max number of bytes to scan from a file. If a scanned file's size is bigger than this value then the rest of the bytes are omitted. Only one of `bytes_limit_per_file` and `bytes_limit_per_file_percent` can be specified. This field can't be set if de-identification is requested. For certain file types, setting this field has no effect. For more information, see Limits on bytes scanned per file (https://docs.cloud.google.com/sensitive-data-protection/docs/supported-file-types#max-byte-size-per-file). |
| `bytesLimitPerFilePercent` | integer (int32) | Max percentage of bytes to scan from a file. The rest are omitted. The number of bytes scanned is rounded down. Must be between 0 and 100, inclusively. Both 0 and 100 means no limit. Defaults to 0. Only one of bytes_limit_per_file and bytes_limit_per_file_percent can be specified. This field can't be set if de-identification is requested. For certain file types, setting this field has no effect. For more information, see Limits on bytes scanned per file (https://docs.cloud.google.com/sensitive-data-protection/docs/supported-file-types#max-byte-size-per-file). |
| `fileSet` | GooglePrivacyDlpV2FileSet | The set of one or more files to scan. |
| `fileTypes` | `array<string enum>` | List of file type groups to include in the scan. If empty, all files are scanned and available data format processors are applied. In addition, the binary content of the selected files is always scanned as well. Images are scanned only as binary if the specified region does not support image inspection and no file_types were specified. Image inspection is restricted to 'global', 'us', 'asia', and 'europe'. Values: `FILE_TYPE_UNSPECIFIED`, `BINARY_FILE`, `TEXT_FILE`, `IMAGE`, `WORD`, `PDF`, `AVRO`, `CSV`, `TSV`, `POWERPOINT`, `EXCEL`. |
| `filesLimitPercent` | integer (int32) | Limits the number of files to scan to this percentage of the input FileSet. Number of files scanned is rounded down. Must be between 0 and 100, inclusively. Both 0 and 100 means no limit. Defaults to 0. |
| `sampleMethod` | string enum | How to sample the data. Values: `SAMPLE_METHOD_UNSPECIFIED`, `TOP`, `RANDOM_START`. |

### `GooglePrivacyDlpV2CloudStoragePath` fields

| Field | Type | Description |
|---|---|---|
| `path` | string | A URL representing a file or path (no wildcards) in Cloud Storage. Example: `gs://[BUCKET_NAME]/dictionary.txt` |

### `GooglePrivacyDlpV2CloudStorageRegex` fields

| Field | Type | Description |
|---|---|---|
| `bucketNameRegex` | string | Optional. Regex to test the bucket name against. If empty, all buckets match. Example: "marketing2021" or "(marketing)\d{4}" will both match the bucket gs://marketing2021 |
| `projectIdRegex` | string | Optional. For organizations, if unset, will match all projects. |

### `GooglePrivacyDlpV2CloudStorageRegexFileSet` fields

| Field | Type | Description |
|---|---|---|
| `bucketName` | string | The name of a Cloud Storage bucket. Required. |
| `excludeRegex` | `array<string>` | A list of regular expressions matching file paths to exclude. All files in the bucket that match at least one of these regular expressions will be excluded from the scan. Regular expressions use RE2 syntax (https://github.com/google/re2/wiki/Syntax); a guide can be found under the google/re2 repository on GitHub. |
| `includeRegex` | `array<string>` | A list of regular expressions matching file paths to include. All files in the bucket that match at least one of these regular expressions will be included in the set of files, except for those that also match an item in `exclude_regex`. Leaving this field empty will match all files by default (this is equivalent to including `.*` in the list). Regular expressions use RE2 syntax (https://github.com/google/re2/wiki/Syntax); a guide can be found under the google/re2 repository on GitHub. |

### `GooglePrivacyDlpV2CloudStorageResourceReference` fields

| Field | Type | Description |
|---|---|---|
| `bucketName` | string | Required. The bucket to scan. |
| `projectId` | string | Required. If within a project-level config, then this must match the config's project id. |

### `GooglePrivacyDlpV2Color` fields

| Field | Type | Description |
|---|---|---|
| `blue` | number (float) | The amount of blue in the color as a value in the interval \[0, 1\]. |
| `green` | number (float) | The amount of green in the color as a value in the interval \[0, 1\]. |
| `red` | number (float) | The amount of red in the color as a value in the interval \[0, 1\]. |

### `GooglePrivacyDlpV2ColumnDataProfile` fields

| Field | Type | Description |
|---|---|---|
| `column` | string | The name of the column. |
| `columnInfoType` | GooglePrivacyDlpV2InfoTypeSummary | If it's been determined this column can be identified as a single type, this will be set. Otherwise the column either has unidentifiable content or mixed types. |
| `columnType` | string enum | The data type of a given column. Values: `COLUMN_DATA_TYPE_UNSPECIFIED`, `TYPE_INT64`, `TYPE_BOOL`, `TYPE_FLOAT64`, `TYPE_STRING`, `TYPE_BYTES`, `TYPE_TIMESTAMP`, `TYPE_DATE`, `TYPE_TIME`, `TYPE_DATETIME`, `TYPE_GEOGRAPHY`, `TYPE_NUMERIC`, `TYPE_RECORD`, `TYPE_BIGNUMERIC`, `TYPE_JSON`, `TYPE_INTERVAL`, `TYPE_RANGE_DATE`, `TYPE_RANGE_DATETIME`, `TYPE_RANGE_TIMESTAMP`. |
| `dataRiskLevel` | GooglePrivacyDlpV2DataRiskLevel | The data risk level for this column. |
| `datasetId` | string | The BigQuery dataset ID, if the resource profiled is a BigQuery table. |
| `datasetLocation` | string | If supported, the location where the dataset's data is stored. See https://docs.cloud.google.com/bigquery/docs/locations for supported BigQuery locations. |
| `datasetProjectId` | string | The Google Cloud project ID that owns the profiled resource. |
| `estimatedNullPercentage` | string enum | Approximate percentage of entries being null in the column. Values: `NULL_PERCENTAGE_LEVEL_UNSPECIFIED`, `NULL_PERCENTAGE_VERY_LOW`, `NULL_PERCENTAGE_LOW`, `NULL_PERCENTAGE_MEDIUM`, `NULL_PERCENTAGE_HIGH`. |
| `estimatedUniquenessScore` | string enum | Approximate uniqueness of the column. Values: `UNIQUENESS_SCORE_LEVEL_UNSPECIFIED`, `UNIQUENESS_SCORE_LOW`, `UNIQUENESS_SCORE_MEDIUM`, `UNIQUENESS_SCORE_HIGH`. |
| `freeTextScore` | number (double) | The likelihood that this column contains free-form text. A value close to 1 may indicate the column is likely to contain free-form or natural language text. Range in 0-1. |
| `name` | string | The name of the profile. |
| `otherMatches` | `array<GooglePrivacyDlpV2OtherInfoTypeSummary>` | Other types found within this column. List will be unordered. |
| `policyState` | string enum | Indicates if a policy tag has been applied to the column. Values: `COLUMN_POLICY_STATE_UNSPECIFIED`, `COLUMN_POLICY_TAGGED`. |
| `profileLastGenerated` | string (google-datetime) | The last time the profile was generated. |
| `profileStatus` | GooglePrivacyDlpV2ProfileStatus | Success or error status from the most recent profile generation attempt. May be empty if the profile is still being generated. |
| `sensitivityScore` | GooglePrivacyDlpV2SensitivityScore | The sensitivity of this column. |
| `state` | string enum | State of a profile. Values: `STATE_UNSPECIFIED`, `RUNNING`, `DONE`. |
| `tableDataProfile` | string | The resource name of the table data profile. |
| `tableFullResource` | string | The resource name of the resource this column is within. |
| `tableId` | string | The table ID. |

### `GooglePrivacyDlpV2Condition` fields

| Field | Type | Description |
|---|---|---|
| `field` | GooglePrivacyDlpV2FieldId | Required. Field within the record this condition is evaluated against. |
| `operator` | string enum | Required. Operator used to compare the field or infoType to the value. Values: `RELATIONAL_OPERATOR_UNSPECIFIED`, `EQUAL_TO`, `NOT_EQUAL_TO`, `GREATER_THAN`, `LESS_THAN`, `GREATER_THAN_OR_EQUALS`, `LESS_THAN_OR_EQUALS`, `EXISTS`. |
| `value` | GooglePrivacyDlpV2Value | Value to compare against. \[Mandatory, except for `EXISTS` tests.\] |

### `GooglePrivacyDlpV2Conditions` fields

| Field | Type | Description |
|---|---|---|
| `conditions` | `array<GooglePrivacyDlpV2Condition>` | A collection of conditions. |

### `GooglePrivacyDlpV2Connection` fields

| Field | Type | Description |
|---|---|---|
| `cloudSql` | GooglePrivacyDlpV2CloudSqlProperties | Connect to a Cloud SQL instance. |
| `errors` | `array<GooglePrivacyDlpV2Error>` | Output only. Set if status == ERROR, to provide additional details. Will store the last 10 errors sorted with the most recent first. |
| `name` | string | Output only. Name of the connection: `projects/{project}/locations/{location}/connections/{name}`. |
| `state` | string enum | Required. The connection's state in its lifecycle. Values: `CONNECTION_STATE_UNSPECIFIED`, `MISSING_CREDENTIALS`, `AVAILABLE`, `ERROR`. |

### `GooglePrivacyDlpV2Container` fields

| Field | Type | Description |
|---|---|---|
| `fullPath` | string | A string representation of the full container name. Examples: - BigQuery: 'Project:DataSetId.TableId' - Cloud Storage: 'gs://Bucket/folders/filename.txt' |
| `projectId` | string | Project where the finding was found. Can be different from the project that owns the finding. |
| `relativePath` | string | The rest of the path after the root. Examples: - For BigQuery table `project_id:dataset_id.table_id`, the relative path is `table_id` - For Cloud Storage file `gs://bucket/folder/filename.txt`, the relative path is `folder/filename.txt` |
| `rootPath` | string | The root of the container. Examples: - For BigQuery table `project_id:dataset_id.table_id`, the root is `dataset_id` - For Cloud Storage file `gs://bucket/folder/filename.txt`, the root is `gs://bucket` |
| `type` | string | Container type, for example BigQuery or Cloud Storage. |
| `updateTime` | string (google-datetime) | Findings container modification timestamp, if applicable. For Cloud Storage, this field contains the last file modification timestamp. For a BigQuery table, this field contains the last_modified_time property. For Datastore, this field isn't populated. |
| `version` | string | Findings container version, if available ("generation" for Cloud Storage). |

### `GooglePrivacyDlpV2ContentItem` fields

| Field | Type | Description |
|---|---|---|
| `batchContentItem` | GooglePrivacyDlpV2BatchContentItem | Represents a batch of items to inspect. |
| `byteItem` | GooglePrivacyDlpV2ByteContentItem | Content data to inspect or redact. Replaces `type` and `data`. |
| `contentMetadata` | GooglePrivacyDlpV2ContentMetadata | User provided metadata for the content. |
| `conversation` | GooglePrivacyDlpV2Conversation | Represents a conversation (either complete or a slice). It is assumed that all included messages are contiguous and ordered in chronological order. |
| `table` | GooglePrivacyDlpV2Table | Structured content for inspection. See https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-text#inspecting_a_table to learn more. |
| `value` | string | String data to inspect or redact. |

### `GooglePrivacyDlpV2ContentLocation` fields

| Field | Type | Description |
|---|---|---|
| `batchContentLocation` | GooglePrivacyDlpV2BatchContentLocation | Location within a batch of content. |
| `containerName` | string | Name of the container where the finding is located. The top level name is the source file name or table name. Names of some common storage containers are formatted as follows: \* BigQuery tables: `{project_id}:{dataset_id}.{table_id}` \* Cloud Storage files: `gs://{bucket}/{path}` \* Datastore namespace: {namespace} Nested names could be absent if the embedded object has no string identifier (for example, an image contained within a document). |
| `containerTimestamp` | string (google-datetime) | Finding container modification timestamp, if applicable. For Cloud Storage, this field contains the last file modification timestamp. For a BigQuery table, this field contains the last_modified_time property. For Datastore, this field isn't populated. |
| `containerVersion` | string | Finding container version, if available ("generation" for Cloud Storage). |
| `conversationLocation` | GooglePrivacyDlpV2ConversationLocation | Location within a conversation. |
| `documentLocation` | GooglePrivacyDlpV2DocumentLocation | Location data for document files. |
| `imageLocation` | GooglePrivacyDlpV2ImageLocation | Location within an image's pixels. |
| `metadataLocation` | GooglePrivacyDlpV2MetadataLocation | Location within the metadata for inspected content. |
| `recordLocation` | GooglePrivacyDlpV2RecordLocation | Location within a row or record of a database table. |

### `GooglePrivacyDlpV2ContentMetadata` fields

| Field | Type | Description |
|---|---|---|
| `fileLabels` | `array<GooglePrivacyDlpV2FileLabel>` | Optional. The file labels associated with the content. |
| `properties` | `array<GooglePrivacyDlpV2KeyValueMetadataProperty>` | User provided key-value pairs of content metadata. |

### `GooglePrivacyDlpV2ContentPolicy` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The creation timestamp of a contentPolicy; output-only field. |
| `defaultAction` | GooglePrivacyDlpV2PolicyAction | Action to take if the content is scanned and no rules match. Defaults to returning an ALLOW verdict if not set. |
| `displayName` | string | Optional. Display name (max 63 chars) |
| `errors` | `array<GooglePrivacyDlpV2Error>` | Output only. A stream of errors encountered when the policy was applied. Output only field. Will return the last 100 errors. Whenever the policy is modified this list will be cleared. |
| `failedToScanSupportedFileType` | GooglePrivacyDlpV2PolicyAction | Optional. Action to take if the content is a supported file type and size but fails to be scanned, for example because the file is encrypted or corrupted. |
| `inputTooLarge` | GooglePrivacyDlpV2PolicyAction | Optional. Action to take if the content is a supported file type but is too large to be scanned. |
| `inspectConfig` | GooglePrivacyDlpV2InspectConfig | Optional. InspectConfig to use to produce findings. |
| `loggingConfigs` | `array<GooglePrivacyDlpV2LoggingConfig>` | Optional. Log the actions taken by the content policy to external systems. |
| `name` | string | Output only. Resource name of the policy. |
| `rules` | `array<GooglePrivacyDlpV2PolicyRule>` | Required. Policies to apply, based on the findings returned by inspection. The first rule to match applies. |
| `unsupportedFileType` | GooglePrivacyDlpV2PolicyAction | Optional. Action to take if the content is an unsupported file type. |
| `updateTime` | string (google-datetime) | Output only. The last update timestamp of a contentPolicy; output-only field. |

### `GooglePrivacyDlpV2Conversation` fields

| Field | Type | Description |
|---|---|---|
| `messages` | `array<GooglePrivacyDlpV2ConversationMessage>` | Messages exchanged within this conversation. The maximum number of messages allowed is 50k. The order of the messages is assumed to be chronological and will be used to index findings in the response. |

### `GooglePrivacyDlpV2ConversationLocation` fields

| Field | Type | Description |
|---|---|---|
| `allMessages` | GooglePrivacyDlpV2AllMessages | If set, indicates that the finding applies to all messages in the conversation. |
| `messageIndex` | integer (int32) | Matches an index of a message in the conversation provided in the request. |

### `GooglePrivacyDlpV2ConversationMessage` fields

| Field | Type | Description |
|---|---|---|
| `content` | string | Deprecated: Use `message_parts` instead. The contents of this message. Only one of `content` and `message_parts` can be set. REST JSON field name of the replacement (a separate field with its own type; see its row): `messageParts` (`message_parts` in the description). |
| `messageParts` | `array<GooglePrivacyDlpV2MessagePart>` | Optional. The parts of the message. Restricted to being at most a single text item. Only one of `content` and `message_parts` can be set. |
| `messageType` | string enum | The type of message. Values: `MESSAGE_TYPE_UNSPECIFIED`, `CONTENT`, `CONTEXT`. |
| `participantId` | string | Optional. The identifier of the participant, for example 'test-user' or 'gemini'. The participant ID can contain lowercase letters, numbers, and hyphens; that is, it must match the regular expression: `^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$`. The maximum length is 63 characters. |

### `GooglePrivacyDlpV2CreateConnectionRequest` fields

| Field | Type | Description |
|---|---|---|
| `connection` | GooglePrivacyDlpV2Connection | Required. The connection resource. |

### `GooglePrivacyDlpV2CreateContentPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `contentPolicy` | GooglePrivacyDlpV2ContentPolicy | Required. The content_policy resource. |
| `contentPolicyId` | string | Optional. The content policy ID can contain uppercase and lowercase letters, numbers, and hyphens; that is, it must match the regular expression: `[a-zA-Z\d-_]+`. The maximum length is 100 characters. If empty, the system will generate a random id. |

### `GooglePrivacyDlpV2CreateDeidentifyTemplateRequest` fields

| Field | Type | Description |
|---|---|---|
| `deidentifyTemplate` | GooglePrivacyDlpV2DeidentifyTemplate | Required. The DeidentifyTemplate to create. |
| `locationId` | string | Deprecated. This field has no effect. |
| `templateId` | string | The template id can contain uppercase and lowercase letters, numbers, and hyphens; that is, it must match the regular expression: `[a-zA-Z\d-_]+`. The maximum length is 100 characters. Can be empty to allow the system to generate one. |

### `GooglePrivacyDlpV2CreateDiscoveryConfigRequest` fields

| Field | Type | Description |
|---|---|---|
| `configId` | string | The config ID can contain uppercase and lowercase letters, numbers, and hyphens; that is, it must match the regular expression: `[a-zA-Z\d-_]+`. The maximum length is 100 characters. Can be empty to allow the system to generate one. |
| `discoveryConfig` | GooglePrivacyDlpV2DiscoveryConfig | Required. The DiscoveryConfig to create. |

### `GooglePrivacyDlpV2CreateDlpJobRequest` fields

| Field | Type | Description |
|---|---|---|
| `inspectJob` | GooglePrivacyDlpV2InspectJobConfig | An inspection job scans a storage repository for InfoTypes. |
| `jobId` | string | The job id can contain uppercase and lowercase letters, numbers, and hyphens; that is, it must match the regular expression: `[a-zA-Z\d-_]+`. The maximum length is 100 characters. Can be empty to allow the system to generate one. |
| `locationId` | string | Deprecated. This field has no effect. |
| `riskJob` | GooglePrivacyDlpV2RiskAnalysisJobConfig | A risk analysis job calculates re-identification risk metrics for a BigQuery table. |

### `GooglePrivacyDlpV2CreateInspectTemplateRequest` fields

| Field | Type | Description |
|---|---|---|
| `inspectTemplate` | GooglePrivacyDlpV2InspectTemplate | Required. The InspectTemplate to create. |
| `locationId` | string | Deprecated. This field has no effect. |
| `templateId` | string | The template id can contain uppercase and lowercase letters, numbers, and hyphens; that is, it must match the regular expression: `[a-zA-Z\d-_]+`. The maximum length is 100 characters. Can be empty to allow the system to generate one. |

### `GooglePrivacyDlpV2CreateJobTriggerRequest` fields

| Field | Type | Description |
|---|---|---|
| `jobTrigger` | GooglePrivacyDlpV2JobTrigger | Required. The JobTrigger to create. |
| `locationId` | string | Deprecated. This field has no effect. |
| `triggerId` | string | The trigger id can contain uppercase and lowercase letters, numbers, and hyphens; that is, it must match the regular expression: `[a-zA-Z\d-_]+`. The maximum length is 100 characters. Can be empty to allow the system to generate one. |

### `GooglePrivacyDlpV2CreateStoredInfoTypeRequest` fields

| Field | Type | Description |
|---|---|---|
| `config` | GooglePrivacyDlpV2StoredInfoTypeConfig | Required. Configuration of the storedInfoType to create. |
| `locationId` | string | Deprecated. This field has no effect. |
| `storedInfoTypeId` | string | The storedInfoType ID can contain uppercase and lowercase letters, numbers, and hyphens; that is, it must match the regular expression: `[a-zA-Z\d-_]+`. The maximum length is 100 characters. Can be empty to allow the system to generate one. |

### `GooglePrivacyDlpV2CryptoDeterministicConfig` fields

| Field | Type | Description |
|---|---|---|
| `context` | GooglePrivacyDlpV2FieldId | A context may be used for higher security and maintaining referential integrity such that the same identifier in two different contexts will be given a distinct surrogate. The context is appended to plaintext value being encrypted. On decryption the provided context is validated against the value used during encryption. If a context was provided during encryption, same context must be provided during decryption as well. If the context is not set, plaintext would be used as is for encryption. If the context is set but: 1. there is no record present when transforming a given value or 2. the field is not present when transforming a given value, plaintext would be used as is for encryption. Note that case (1) is expected when an `InfoTypeTransformation` is applied to both structured and unstructured `ContentItem`s. |
| `cryptoKey` | GooglePrivacyDlpV2CryptoKey | The key used by the encryption function. For deterministic encryption using AES-SIV, the provided key is internally expanded to 64 bytes prior to use. |
| `surrogateInfoType` | GooglePrivacyDlpV2InfoType | The custom info type to annotate the surrogate with. This annotation will be applied to the surrogate by prefixing it with the name of the custom info type followed by the number of characters comprising the surrogate. The following scheme defines the format: {info type name}({surrogate character count}):{surrogate} For example, if the name of custom info type is 'MY_TOKEN_INFO_TYPE' and the surrogate is 'abc', the full replacement value will be: 'MY_TOKEN_INFO_TYPE(3):abc' This annotation identifies the surrogate when inspecting content using the custom info type 'Surrogate'. This facilitates reversal of the surrogate when it occurs in free text. Note: For record transformations where the entire cell in a table is being transformed, surrogates are not mandatory. Surrogates are used to denote the location of the token and are necessary for re-identification in free form text. In order for inspection to work properly, the name of this info type must not occur naturally anywhere in your data; otherwise, inspection may either - reverse a surrogate that does not correspond to an actual identifier - be unable to parse the surrogate and result in an error Therefore, choose your custom info type name carefully after considering what your data looks like. One way to select a name that has a high chance of yielding reliable detection is to include one or more unicode characters that are highly improbable to exist in your data. For example, assuming your data is entered from a regular ASCII keyboard, the symbol with the hex code point 29DD might be used like so: ⧝MY_TOKEN_TYPE. |

### `GooglePrivacyDlpV2CryptoHashConfig` fields

| Field | Type | Description |
|---|---|---|
| `cryptoKey` | GooglePrivacyDlpV2CryptoKey | The key used by the hash function. |

### `GooglePrivacyDlpV2CryptoKey` fields

| Field | Type | Description |
|---|---|---|
| `kmsWrapped` | GooglePrivacyDlpV2KmsWrappedCryptoKey | Key wrapped using Cloud KMS |
| `transient` | GooglePrivacyDlpV2TransientCryptoKey | Transient crypto key |
| `unwrapped` | GooglePrivacyDlpV2UnwrappedCryptoKey | Unwrapped crypto key |

### `GooglePrivacyDlpV2CryptoReplaceFfxFpeConfig` fields

| Field | Type | Description |
|---|---|---|
| `commonAlphabet` | string enum | Common alphabets. Values: `FFX_COMMON_NATIVE_ALPHABET_UNSPECIFIED`, `NUMERIC`, `HEXADECIMAL`, `UPPER_CASE_ALPHA_NUMERIC`, `ALPHA_NUMERIC`. |
| `context` | GooglePrivacyDlpV2FieldId | The 'tweak', a context may be used for higher security since the same identifier in two different contexts won't be given the same surrogate. If the context is not set, a default tweak will be used. If the context is set but: 1. there is no record present when transforming a given value or 1. the field is not present when transforming a given value, a default tweak will be used. Note that case (1) is expected when an `InfoTypeTransformation` is applied to both structured and unstructured `ContentItem`s. Currently, the referenced field may be of value type integer or string. The tweak is constructed as a sequence of bytes in big endian byte order such that: - a 64 bit integer is encoded followed by a single byte of value 1 - a string is encoded in UTF-8 format followed by a single byte of value 2 |
| `cryptoKey` | GooglePrivacyDlpV2CryptoKey | Required. The key used by the encryption algorithm. |
| `customAlphabet` | string | This is supported by mapping these to the alphanumeric characters that the FFX mode natively supports. This happens before/after encryption/decryption. Each character listed must appear only once. Number of characters must be in the range \[2, 95\]. This must be encoded as ASCII. The order of characters does not matter. The full list of allowed characters is: `0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz~`, then the backtick character (grave accent, U+0060), then `!@#$%^&*()_-+={[}]\|\:;"'<,>.?/` (one list split around the backtick; see Notes) |
| `radix` | integer (int32) | The native way to select the alphabet. Must be in the range \[2, 95\]. |
| `surrogateInfoType` | GooglePrivacyDlpV2InfoType | The custom infoType to annotate the surrogate with. This annotation will be applied to the surrogate by prefixing it with the name of the custom infoType followed by the number of characters comprising the surrogate. The following scheme defines the format: info_type_name(surrogate_character_count):surrogate For example, if the name of custom infoType is 'MY_TOKEN_INFO_TYPE' and the surrogate is 'abc', the full replacement value will be: 'MY_TOKEN_INFO_TYPE(3):abc' This annotation identifies the surrogate when inspecting content using the custom infoType `SurrogateType` (https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/InspectConfig#surrogatetype). This facilitates reversal of the surrogate when it occurs in free text. In order for inspection to work properly, the name of this infoType must not occur naturally anywhere in your data; otherwise, inspection may find a surrogate that does not correspond to an actual identifier. Therefore, choose your custom infoType name carefully after considering what your data looks like. One way to select a name that has a high chance of yielding reliable detection is to include one or more unicode characters that are highly improbable to exist in your data. For example, assuming your data is entered from a regular ASCII keyboard, the symbol with the hex code point 29DD might be used like so: ⧝MY_TOKEN_TYPE |

### `GooglePrivacyDlpV2CustomInfoType` fields

| Field | Type | Description |
|---|---|---|
| `detectionRules` | `array<GooglePrivacyDlpV2DetectionRule>` | Set of detection rules to apply to all findings of this CustomInfoType. Rules are applied in the order that they are specified. Only supported for the `dictionary`, `regex`, and `stored_type` CustomInfoTypes. |
| `dictionary` | GooglePrivacyDlpV2Dictionary | A list of phrases to detect as a CustomInfoType. |
| `exclusionType` | string enum | If set to EXCLUSION_TYPE_EXCLUDE this infoType will not cause a finding to be returned. It still can be used for rules matching. Only supported for the `dictionary`, `regex`, and `stored_type` CustomInfoTypes. Values: `EXCLUSION_TYPE_UNSPECIFIED`, `EXCLUSION_TYPE_EXCLUDE`. |
| `fileLabelInfoType` | GooglePrivacyDlpV2FileLabelInfoType | File label to detect. |
| `infoType` | GooglePrivacyDlpV2InfoType | CustomInfoType can either be a new infoType, or an extension of built-in infoType, when the name matches one of existing infoTypes and that infoType is specified in `InspectContent.info_types` field. Specifying the latter adds findings to the one detected by the system. If built-in info type is not specified in `InspectContent.info_types` list then the name is treated as a custom info type. |
| `likelihood` | string enum | Likelihood to return for this CustomInfoType. This base value can be altered by a detection rule if the finding meets the criteria specified by the rule. Defaults to `VERY_LIKELY` if not specified. Values: `LIKELIHOOD_UNSPECIFIED`, `VERY_UNLIKELY`, `UNLIKELY`, `POSSIBLE`, `LIKELY`, `VERY_LIKELY`. |
| `metadataKeyValueExpression` | GooglePrivacyDlpV2MetadataKeyValueExpression | Key-value pair to detect in the metadata. |
| `regex` | GooglePrivacyDlpV2Regex | Regular expression based CustomInfoType. |
| `sensitivityScore` | GooglePrivacyDlpV2SensitivityScore | Sensitivity for this CustomInfoType. If this CustomInfoType extends an existing InfoType, the sensitivity here will take precedence over that of the original InfoType. If unset for a CustomInfoType, it will default to HIGH. This only applies to data profiling. |
| `storedType` | GooglePrivacyDlpV2StoredType | Loads an existing `StoredInfoType` resource. |
| `surrogateType` | GooglePrivacyDlpV2SurrogateType | Message for detecting output from deidentification transformations that support reversing. |

### `GooglePrivacyDlpV2DataProfileAction` fields

| Field | Type | Description |
|---|---|---|
| `exportData` | GooglePrivacyDlpV2Export | Export data profiles into a provided location. |
| `pubSubNotification` | GooglePrivacyDlpV2PubSubNotification | Publish a message into the Pub/Sub topic. |
| `publishToChronicle` | GooglePrivacyDlpV2PublishToChronicle | Publishes generated data profiles to Google Security Operations. For more information, see Use Sensitive Data Protection data in context-aware analytics (https://docs.cloud.google.com/chronicle/docs/detection/usecase-dlp-high-risk-user-download). |
| `publishToDataplexCatalog` | GooglePrivacyDlpV2PublishToDataplexCatalog | Publishes a portion of each profile to Dataplex Universal Catalog with the aspect type Sensitive Data Protection Profile. |
| `publishToScc` | GooglePrivacyDlpV2PublishToSecurityCommandCenter | Publishes findings to Security Command Center for each data profile. |
| `tagResources` | GooglePrivacyDlpV2TagResources | Tags the profiled resources with the specified tag values. |

### `GooglePrivacyDlpV2DataProfileBigQueryRowSchema` fields

| Field | Type | Description |
|---|---|---|
| `columnProfile` | GooglePrivacyDlpV2ColumnDataProfile | Column data profile column |
| `fileStoreProfile` | GooglePrivacyDlpV2FileStoreDataProfile | File store data profile column. |
| `tableProfile` | GooglePrivacyDlpV2TableDataProfile | Table data profile column |

### `GooglePrivacyDlpV2DataProfileConfigSnapshot` fields

| Field | Type | Description |
|---|---|---|
| `dataProfileJob` | GooglePrivacyDlpV2DataProfileJobConfig | A copy of the configuration used to generate this profile. This is deprecated, and the DiscoveryConfig field is preferred moving forward. DataProfileJobConfig will still be written here for Discovery in BigQuery for backwards compatibility, but will not be updated with new fields, while DiscoveryConfig will. |
| `discoveryConfig` | GooglePrivacyDlpV2DiscoveryConfig | A copy of the configuration used to generate this profile. |
| `inspectConfig` | GooglePrivacyDlpV2InspectConfig | A copy of the inspection config used to generate this profile. This is a copy of the inspect_template specified in `DataProfileJobConfig`. |
| `inspectTemplateModifiedTime` | string (google-datetime) | Timestamp when the template was modified |
| `inspectTemplateName` | string | Name of the inspection template used to generate this profile |

### `GooglePrivacyDlpV2DataProfileFinding` fields

| Field | Type | Description |
|---|---|---|
| `dataProfileResourceName` | string | Resource name of the data profile associated with the finding. |
| `dataSourceType` | GooglePrivacyDlpV2DataSourceType | The type of the resource that was profiled. |
| `findingId` | string | A unique identifier for the finding. |
| `fullResourceName` | string | The full resource name (https://cloud.google.com/apis/design/resource_names#full_resource_name) of the resource profiled for this finding. |
| `infotype` | GooglePrivacyDlpV2InfoType | The type of content (https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference) that might have been found. |
| `location` | GooglePrivacyDlpV2DataProfileFindingLocation | Where the content was found. |
| `quote` | string | The content that was found. Even if the content is not textual, it may be converted to a textual representation here. If the finding exceeds 4096 bytes in length, the quote may be omitted. |
| `quoteInfo` | GooglePrivacyDlpV2QuoteInfo | Contains data parsed from quotes. Currently supported infoTypes: DATE, DATE_OF_BIRTH, and TIME. |
| `resourceVisibility` | string enum | How broadly a resource has been shared. Values: `RESOURCE_VISIBILITY_UNSPECIFIED`, `RESOURCE_VISIBILITY_PUBLIC`, `RESOURCE_VISIBILITY_INCONCLUSIVE`, `RESOURCE_VISIBILITY_RESTRICTED`. |
| `timestamp` | string (google-datetime) | Timestamp when the finding was detected. |

### `GooglePrivacyDlpV2DataProfileFindingLocation` fields

| Field | Type | Description |
|---|---|---|
| `containerName` | string | Name of the container where the finding is located. The top-level name is the source file name or table name. Names of some common storage containers are formatted as follows: \* BigQuery tables: `{project_id}:{dataset_id}.{table_id}` \* Cloud Storage files: `gs://{bucket}/{path}` |
| `dataProfileFindingRecordLocation` | GooglePrivacyDlpV2DataProfileFindingRecordLocation | Location of a finding within a resource that produces a table data profile. |

### `GooglePrivacyDlpV2DataProfileFindingRecordLocation` fields

| Field | Type | Description |
|---|---|---|
| `field` | GooglePrivacyDlpV2FieldId | Field ID of the column containing the finding. |

### `GooglePrivacyDlpV2DataProfileJobConfig` fields

| Field | Type | Description |
|---|---|---|
| `dataProfileActions` | `array<GooglePrivacyDlpV2DataProfileAction>` | Actions to execute at the completion of the job. |
| `inspectTemplates` | `array<string>` | Detection logic for profile generation. Not all template features are used by profiles. FindingLimits, include_quote and exclude_info_types have no impact on data profiling. Multiple templates may be provided if there is data in multiple regions. At most one template must be specified per-region (including "global"). Each region is scanned using the applicable template. If no region-specific template is specified, but a "global" template is specified, it will be copied to that region and used instead. If no global or region-specific template is provided for a region with data, that region's data will not be scanned. For more information, see https://docs.cloud.google.com/sensitive-data-protection/docs/data-profiles#data-residency. |
| `location` | GooglePrivacyDlpV2DataProfileLocation | The data to scan. |
| `otherCloudStartingLocation` | GooglePrivacyDlpV2OtherCloudDiscoveryStartingLocation | Must be set only when scanning other clouds. |
| `projectId` | string | The project that will run the scan. The DLP service account that exists within this project must have access to all resources that are profiled, and the DLP API must be enabled. |

### `GooglePrivacyDlpV2DataProfileLocation` fields

| Field | Type | Description |
|---|---|---|
| `folderId` | string (int64) | The ID of the folder within an organization to scan. |
| `organizationId` | string (int64) | The ID of an organization to scan. |

### `GooglePrivacyDlpV2DataProfilePubSubCondition` fields

| Field | Type | Description |
|---|---|---|
| `expressions` | GooglePrivacyDlpV2PubSubExpressions | An expression. |

### `GooglePrivacyDlpV2DataProfilePubSubMessage` fields

| Field | Type | Description |
|---|---|---|
| `event` | string enum | The event that caused the Pub/Sub message to be sent. Values: `EVENT_TYPE_UNSPECIFIED`, `NEW_PROFILE`, `CHANGED_PROFILE`, `SCORE_INCREASED`, `ERROR_CHANGED`. |
| `fileStoreProfile` | GooglePrivacyDlpV2FileStoreDataProfile | If `DetailLevel` is `FILE_STORE_PROFILE` this will be fully populated. Otherwise, if `DetailLevel` is `RESOURCE_NAME`, then only `name` and `file_store_path` will be populated. |
| `profile` | GooglePrivacyDlpV2TableDataProfile | If `DetailLevel` is `TABLE_PROFILE` this will be fully populated. Otherwise, if `DetailLevel` is `RESOURCE_NAME`, then only `name` and `full_resource` will be populated. |

### `GooglePrivacyDlpV2DataRiskLevel` fields

| Field | Type | Description |
|---|---|---|
| `score` | string enum | The score applied to the resource. Values: `RISK_SCORE_UNSPECIFIED`, `RISK_LOW`, `RISK_UNKNOWN`, `RISK_MODERATE`, `RISK_HIGH`. |

### `GooglePrivacyDlpV2DataSourceType` fields

| Field | Type | Description |
|---|---|---|
| `dataSource` | string | A string that identifies the type of resource being profiled. Current values: \* google/bigquery/table \* google/project \* google/sql/table \* google/gcs/bucket |

### `GooglePrivacyDlpV2DatabaseResourceCollection` fields

| Field | Type | Description |
|---|---|---|
| `includeRegexes` | GooglePrivacyDlpV2DatabaseResourceRegexes | A collection of regular expressions to match a database resource against. |

### `GooglePrivacyDlpV2DatabaseResourceReference` fields

| Field | Type | Description |
|---|---|---|
| `database` | string | Required. Name of a database within the instance. |
| `databaseResource` | string | Required. Name of a database resource, for example, a table within the database. |
| `instance` | string | Required. The instance where this resource is located. For example: Cloud SQL instance ID. |
| `projectId` | string | Required. If within a project-level config, then this must match the config's project ID. |

### `GooglePrivacyDlpV2DatabaseResourceRegex` fields

| Field | Type | Description |
|---|---|---|
| `databaseRegex` | string | Regex to test the database name against. If empty, all databases match. |
| `databaseResourceNameRegex` | string | Regex to test the database resource's name against. An example of a database resource name is a table's name. Other database resource names like view names could be included in the future. If empty, all database resources match. |
| `instanceRegex` | string | Regex to test the instance name against. If empty, all instances match. |
| `projectIdRegex` | string | For organizations, if unset, will match all projects. Has no effect for configurations created within a project. |

### `GooglePrivacyDlpV2DatabaseResourceRegexes` fields

| Field | Type | Description |
|---|---|---|
| `patterns` | `array<GooglePrivacyDlpV2DatabaseResourceRegex>` | A group of regular expression patterns to match against one or more database resources. Maximum of 100 entries. The sum of all regular expression's length can't exceed 10 KiB. |

### `GooglePrivacyDlpV2DatastoreKey` fields

| Field | Type | Description |
|---|---|---|
| `entityKey` | GooglePrivacyDlpV2Key | Datastore entity key. |

### `GooglePrivacyDlpV2DatastoreOptions` fields

| Field | Type | Description |
|---|---|---|
| `kind` | GooglePrivacyDlpV2KindExpression | The kind to process. |
| `partitionId` | GooglePrivacyDlpV2PartitionId | A partition ID identifies a grouping of entities. The grouping is always by project and namespace, however the namespace ID may be empty. |

### `GooglePrivacyDlpV2DateShiftConfig` fields

| Field | Type | Description |
|---|---|---|
| `context` | GooglePrivacyDlpV2FieldId | Points to the field that contains the context, for example, an entity id. If set, must also set cryptoKey. If set, shift will be consistent for the given context. |
| `cryptoKey` | GooglePrivacyDlpV2CryptoKey | Causes the shift to be computed based on this key and the context. This results in the same shift for the same context and crypto_key. If set, must also set context. Can only be applied to table items. |
| `lowerBoundDays` | integer (int32) | Required. For example, -5 means shift date to at most 5 days back in the past. |
| `upperBoundDays` | integer (int32) | Required. Range of shift in days. Actual shift will be selected at random within this range (inclusive ends). Negative means shift to earlier in time. Must not be more than 365250 days (1000 years) each direction. For example, 3 means shift date to at most 3 days into the future. |

### `GooglePrivacyDlpV2DateTime` fields

| Field | Type | Description |
|---|---|---|
| `date` | GoogleTypeDate | One or more of the following must be set. Must be a valid date or time value. |
| `dayOfWeek` | string enum | Day of week Values: `DAY_OF_WEEK_UNSPECIFIED`, `MONDAY`, `TUESDAY`, `WEDNESDAY`, `THURSDAY`, `FRIDAY`, `SATURDAY`, `SUNDAY`. |
| `time` | GoogleTypeTimeOfDay | Time of day |
| `timeZone` | GooglePrivacyDlpV2TimeZone | Time zone |

### `GooglePrivacyDlpV2Deidentify` fields

| Field | Type | Description |
|---|---|---|
| `cloudStorageOutput` | string | Required. User settable Cloud Storage bucket and folders to store de-identified files. This field must be set for Cloud Storage deidentification. The output Cloud Storage bucket must be different from the input bucket. De-identified files will overwrite files in the output path. Form of: gs://bucket/folder/ or gs://bucket |
| `fileTypesToTransform` | `array<string enum>` | List of user-specified file type groups to transform. If specified, only the files with these file types are transformed. If empty, all supported files are transformed. Supported types may be automatically added over time. Any unsupported file types that are set in this field are excluded from de-identification. An error is recorded for each unsupported file in the TransformationDetails output table. Currently the only file types supported are: IMAGES, TEXT_FILES, CSV, TSV. Values: `FILE_TYPE_UNSPECIFIED`, `BINARY_FILE`, `TEXT_FILE`, `IMAGE`, `WORD`, `PDF`, `AVRO`, `CSV`, `TSV`, `POWERPOINT`, `EXCEL`. |
| `transformationConfig` | GooglePrivacyDlpV2TransformationConfig | User specified deidentify templates and configs for structured, unstructured, and image files. |
| `transformationDetailsStorageConfig` | GooglePrivacyDlpV2TransformationDetailsStorageConfig | Config for storing transformation details. This field specifies the configuration for storing detailed metadata about each transformation performed during a de-identification process. The metadata is stored separately from the de-identified content itself and provides a granular record of both successful transformations and any failures that occurred. Enabling this configuration is essential for users who need to access comprehensive information about the status, outcome, and specifics of each transformation. The details are captured in the TransformationDetails message for each operation. Key use cases: \* \*\*Auditing and compliance\*\* \* Provides a verifiable audit trail of de-identification activities, which is crucial for meeting regulatory requirements and internal data governance policies. \* Logs what data was transformed, what transformations were applied, when they occurred, and their success status. This helps demonstrate accountability and due diligence in protecting sensitive data. \* \*\*Troubleshooting and debugging\*\* \* Offers detailed error messages and context if a transformation fails. This information is useful for diagnosing and resolving issues in the de-identification pipeline. \* Helps pinpoint the exact location and nature of failures, speeding up the debugging process. \* \*\*Process verification and quality assurance\*\* \* Allows users to confirm that de-identification rules and transformations were applied correctly and consistently across the dataset as intended. \* Helps in verifying the effectiveness of the chosen de-identification strategies. \* \*\*Data lineage and impact analysis\*\* \* Creates a record of how data elements were modified, contributing to data lineage. This is useful for understanding the provenance of de-identified data. \* Aids in assessing the potential impact of de-identification choices on downstream analytical processes or data usability. \* \*\*Reporting and operational insights\*\* \* You can analyze the metadata stored in a queryable BigQuery table to generate reports on transformation success rates, common error types, processing volumes (e.g., transformedBytes), and the types of transformations applied. \* These insights can inform optimization of de-identification configurations and resource planning. To take advantage of these benefits, set this configuration. The stored details include a description of the transformation, success or error codes, error messages, the number of bytes transformed, the location of the transformed content, and identifiers for the job and source data. |

### `GooglePrivacyDlpV2DeidentifyConfig` fields

| Field | Type | Description |
|---|---|---|
| `imageTransformations` | GooglePrivacyDlpV2ImageTransformations | Treat the dataset as an image and redact. |
| `infoTypeTransformations` | GooglePrivacyDlpV2InfoTypeTransformations | Treat the dataset as free-form text and apply the same free text transformation everywhere. |
| `recordTransformations` | GooglePrivacyDlpV2RecordTransformations | Treat the dataset as structured. Transformations can be applied to specific locations within structured datasets, such as transforming a column within a table. |
| `transformationErrorHandling` | GooglePrivacyDlpV2TransformationErrorHandling | Mode for handling transformation errors. If left unspecified, the default mode is `TransformationErrorHandling.ThrowError`. |

### `GooglePrivacyDlpV2DeidentifyContentRequest` fields

| Field | Type | Description |
|---|---|---|
| `deidentifyConfig` | GooglePrivacyDlpV2DeidentifyConfig | Configuration for the de-identification of the content item. Items specified here will override the template referenced by the deidentify_template_name argument. |
| `deidentifyTemplateName` | string | Template to use. Any configuration directly specified in deidentify_config will override those set in the template. Singular fields that are set in this request will replace their corresponding fields in the template. Repeated fields are appended. Singular sub-messages and groups are recursively merged. |
| `inspectConfig` | GooglePrivacyDlpV2InspectConfig | Configuration for the inspector. Items specified here will override the template referenced by the inspect_template_name argument. |
| `inspectTemplateName` | string | Template to use. Any configuration directly specified in inspect_config will override those set in the template. Singular fields that are set in this request will replace their corresponding fields in the template. Repeated fields are appended. Singular sub-messages and groups are recursively merged. |
| `item` | GooglePrivacyDlpV2ContentItem | The item to de-identify. Will be treated as text. This value must be of type Table if your deidentify_config is a RecordTransformations object. |
| `locationId` | string | Deprecated. This field has no effect. |

### `GooglePrivacyDlpV2DeidentifyContentResponse` fields

| Field | Type | Description |
|---|---|---|
| `item` | GooglePrivacyDlpV2ContentItem | The de-identified item. |
| `overview` | GooglePrivacyDlpV2TransformationOverview | An overview of the changes that were made on the `item`. |

### `GooglePrivacyDlpV2DeidentifyDataSourceDetails` fields

| Field | Type | Description |
|---|---|---|
| `deidentifyStats` | GooglePrivacyDlpV2DeidentifyDataSourceStats | Stats about the de-identification operation. |
| `requestedOptions` | GooglePrivacyDlpV2RequestedDeidentifyOptions | De-identification config used for the request. |

### `GooglePrivacyDlpV2DeidentifyDataSourceStats` fields

| Field | Type | Description |
|---|---|---|
| `transformationCount` | string (int64) | Number of successfully applied transformations. |
| `transformationErrorCount` | string (int64) | Number of errors encountered while trying to apply transformations. |
| `transformedBytes` | string (int64) | Total size in bytes that were transformed in some way. |

### `GooglePrivacyDlpV2DeidentifyTemplate` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The creation timestamp of an inspectTemplate. |
| `deidentifyConfig` | GooglePrivacyDlpV2DeidentifyConfig | The core content of the template. |
| `description` | string | Short description (max 256 chars). |
| `displayName` | string | Display name (max 256 chars). |
| `name` | string | Output only. The template name. The template will have one of the following formats: `projects/PROJECT_ID/deidentifyTemplates/TEMPLATE_ID` OR `organizations/ORGANIZATION_ID/deidentifyTemplates/TEMPLATE_ID` |
| `updateTime` | string (google-datetime) | Output only. The last update timestamp of an inspectTemplate. |

### `GooglePrivacyDlpV2DeltaPresenceEstimationConfig` fields

| Field | Type | Description |
|---|---|---|
| `auxiliaryTables` | `array<GooglePrivacyDlpV2StatisticalTable>` | Several auxiliary tables can be used in the analysis. Each custom_tag used to tag a quasi-identifiers field must appear in exactly one field of one auxiliary table. |
| `quasiIds` | `array<GooglePrivacyDlpV2QuasiId>` | Required. Fields considered to be quasi-identifiers. No two fields can have the same tag. |
| `regionCode` | string | ISO 3166-1 alpha-2 region code to use in the statistical modeling. Set if no column is tagged with a region-specific InfoType (like US_ZIP_5) or a region code. |

### `GooglePrivacyDlpV2DeltaPresenceEstimationHistogramBucket` fields

| Field | Type | Description |
|---|---|---|
| `bucketSize` | string (int64) | Number of records within these probability bounds. |
| `bucketValueCount` | string (int64) | Total number of distinct quasi-identifier tuple values in this bucket. |
| `bucketValues` | `array<GooglePrivacyDlpV2DeltaPresenceEstimationQuasiIdValues>` | Sample of quasi-identifier tuple values in this bucket. The total number of classes returned per bucket is capped at 20. |
| `maxProbability` | number (double) | Always greater than or equal to min_probability. |
| `minProbability` | number (double) | Between 0 and 1. |

### `GooglePrivacyDlpV2DeltaPresenceEstimationQuasiIdValues` fields

| Field | Type | Description |
|---|---|---|
| `estimatedProbability` | number (double) | The estimated probability that a given individual sharing these quasi-identifier values is in the dataset. This value, typically called δ, is the ratio between the number of records in the dataset with these quasi-identifier values, and the total number of individuals (inside \*and\* outside the dataset) with these quasi-identifier values. For example, if there are 15 individuals in the dataset who share the same quasi-identifier values, and an estimated 100 people in the entire population with these values, then δ is 0.15. |
| `quasiIdsValues` | `array<GooglePrivacyDlpV2Value>` | The quasi-identifier values. |

### `GooglePrivacyDlpV2DeltaPresenceEstimationResult` fields

| Field | Type | Description |
|---|---|---|
| `deltaPresenceEstimationHistogram` | `array<GooglePrivacyDlpV2DeltaPresenceEstimationHistogramBucket>` | The intervals \[min_probability, max_probability) do not overlap. If a value doesn't correspond to any such interval, the associated frequency is zero. For example, the following records: {min_probability: 0, max_probability: 0.1, frequency: 17} {min_probability: 0.2, max_probability: 0.3, frequency: 42} {min_probability: 0.3, max_probability: 0.4, frequency: 99} mean that there are no record with an estimated probability in \[0.1, 0.2) nor larger or equal to 0.4. |

### `GooglePrivacyDlpV2DetectionRule` fields

| Field | Type | Description |
|---|---|---|
| `hotwordRule` | GooglePrivacyDlpV2HotwordRule | Hotword-based detection rule. |

### `GooglePrivacyDlpV2Dictionary` fields

| Field | Type | Description |
|---|---|---|
| `cloudStoragePath` | GooglePrivacyDlpV2CloudStoragePath | Newline-delimited file of words in Cloud Storage. Only a single file is accepted. |
| `wordList` | GooglePrivacyDlpV2WordList | List of words or phrases to search for. |

### `GooglePrivacyDlpV2DiscoveryBigQueryConditions` fields

| Field | Type | Description |
|---|---|---|
| `createdAfter` | string (google-datetime) | BigQuery table must have been created after this date. Used to avoid backfilling. |
| `orConditions` | GooglePrivacyDlpV2OrConditions | At least one of the conditions must be true for a table to be scanned. |
| `typeCollection` | string enum | Restrict discovery to categories of table types. Values: `BIG_QUERY_COLLECTION_UNSPECIFIED`, `BIG_QUERY_COLLECTION_ALL_TYPES`, `BIG_QUERY_COLLECTION_ONLY_SUPPORTED_TYPES`. |
| `types` | GooglePrivacyDlpV2BigQueryTableTypes | Restrict discovery to specific table types. |

### `GooglePrivacyDlpV2DiscoveryBigQueryFilter` fields

| Field | Type | Description |
|---|---|---|
| `otherTables` | GooglePrivacyDlpV2AllOtherBigQueryTables | Catch-all. This should always be the last filter in the list because anything above it will apply first. Should only appear once in a configuration. If none is specified, a default one will be added automatically. |
| `tableReference` | GooglePrivacyDlpV2TableReference | The table to scan. Discovery configurations including this can only include one DiscoveryTarget (the DiscoveryTarget with this TableReference). |
| `tables` | GooglePrivacyDlpV2BigQueryTableCollection | A specific set of tables for this filter to apply to. A table collection must be specified in only one filter per config. If a table id or dataset is empty, Cloud DLP assumes all tables in that collection must be profiled. Must specify a project ID. |

### `GooglePrivacyDlpV2DiscoveryCloudSqlConditions` fields

| Field | Type | Description |
|---|---|---|
| `databaseEngines` | `array<string enum>` | Optional. Database engines that should be profiled. Optional. Defaults to ALL_SUPPORTED_DATABASE_ENGINES if unspecified. Values: `DATABASE_ENGINE_UNSPECIFIED`, `ALL_SUPPORTED_DATABASE_ENGINES`, `MYSQL`, `POSTGRES`. |
| `types` | `array<string enum>` | Data profiles will only be generated for the database resource types specified in this field. If not specified, defaults to \[DATABASE_RESOURCE_TYPE_ALL_SUPPORTED_TYPES\]. Values: `DATABASE_RESOURCE_TYPE_UNSPECIFIED`, `DATABASE_RESOURCE_TYPE_ALL_SUPPORTED_TYPES`, `DATABASE_RESOURCE_TYPE_TABLE`. |

### `GooglePrivacyDlpV2DiscoveryCloudSqlFilter` fields

| Field | Type | Description |
|---|---|---|
| `collection` | GooglePrivacyDlpV2DatabaseResourceCollection | A specific set of database resources for this filter to apply to. |
| `databaseResourceReference` | GooglePrivacyDlpV2DatabaseResourceReference | The database resource to scan. Targets including this can only include one target (the target with this database resource reference). |
| `others` | GooglePrivacyDlpV2AllOtherDatabaseResources | Catch-all. This should always be the last target in the list because anything above it will apply first. Should only appear once in a configuration. If none is specified, a default one will be added automatically. |

### `GooglePrivacyDlpV2DiscoveryCloudSqlGenerationCadence` fields

| Field | Type | Description |
|---|---|---|
| `inspectTemplateModifiedCadence` | GooglePrivacyDlpV2DiscoveryInspectTemplateModifiedCadence | Governs when to update data profiles when the inspection rules defined by the `InspectTemplate` change. If not set, changing the template will not cause a data profile to update. |
| `refreshFrequency` | string enum | Data changes (non-schema changes) in Cloud SQL tables can't trigger reprofiling. If you set this field, profiles are refreshed at this frequency regardless of whether the underlying tables have changed. Defaults to never. Values: `UPDATE_FREQUENCY_UNSPECIFIED`, `UPDATE_FREQUENCY_NEVER`, `UPDATE_FREQUENCY_DAILY`, `UPDATE_FREQUENCY_MONTHLY`. |
| `schemaModifiedCadence` | GooglePrivacyDlpV2SchemaModifiedCadence | When to reprofile if the schema has changed. |

### `GooglePrivacyDlpV2DiscoveryCloudStorageConditions` fields

| Field | Type | Description |
|---|---|---|
| `includedBucketAttributes` | `array<string enum>` | Required. Only objects with the specified attributes will be scanned. Defaults to \[ALL_SUPPORTED_BUCKETS\] if unset. Values: `CLOUD_STORAGE_BUCKET_ATTRIBUTE_UNSPECIFIED`, `ALL_SUPPORTED_BUCKETS`, `AUTOCLASS_DISABLED`, `AUTOCLASS_ENABLED`. |
| `includedObjectAttributes` | `array<string enum>` | Required. Only objects with the specified attributes will be scanned. If an object has one of the specified attributes but is inside an excluded bucket, it will not be scanned. Defaults to \[ALL_SUPPORTED_OBJECTS\]. A profile will be created even if no objects match the included_object_attributes. Values: `CLOUD_STORAGE_OBJECT_ATTRIBUTE_UNSPECIFIED`, `ALL_SUPPORTED_OBJECTS`, `STANDARD`, `NEARLINE`, `COLDLINE`, `ARCHIVE`, `REGIONAL`, `MULTI_REGIONAL`, `DURABLE_REDUCED_AVAILABILITY`. |

### `GooglePrivacyDlpV2DiscoveryCloudStorageFilter` fields

| Field | Type | Description |
|---|---|---|
| `cloudStorageResourceReference` | GooglePrivacyDlpV2CloudStorageResourceReference | Optional. The bucket to scan. Targets including this can only include one target (the target with this bucket). This enables profiling the contents of a single bucket, while the other options allow for easy profiling of many bucets within a project or an organization. |
| `collection` | GooglePrivacyDlpV2FileStoreCollection | Optional. A specific set of buckets for this filter to apply to. |
| `others` | GooglePrivacyDlpV2AllOtherResources | Optional. Catch-all. This should always be the last target in the list because anything above it will apply first. Should only appear once in a configuration. If none is specified, a default one will be added automatically. |

### `GooglePrivacyDlpV2DiscoveryCloudStorageGenerationCadence` fields

| Field | Type | Description |
|---|---|---|
| `inspectTemplateModifiedCadence` | GooglePrivacyDlpV2DiscoveryInspectTemplateModifiedCadence | Optional. Governs when to update data profiles when the inspection rules defined by the `InspectTemplate` change. If not set, changing the template will not cause a data profile to update. |
| `refreshFrequency` | string enum | Optional. Data changes in Cloud Storage can't trigger reprofiling. If you set this field, profiles are refreshed at this frequency regardless of whether the underlying buckets have changed. Defaults to never. Values: `UPDATE_FREQUENCY_UNSPECIFIED`, `UPDATE_FREQUENCY_NEVER`, `UPDATE_FREQUENCY_DAILY`, `UPDATE_FREQUENCY_MONTHLY`. |

### `GooglePrivacyDlpV2DiscoveryConfig` fields

| Field | Type | Description |
|---|---|---|
| `actions` | `array<GooglePrivacyDlpV2DataProfileAction>` | Actions to execute at the completion of scanning. |
| `createTime` | string (google-datetime) | Output only. The creation timestamp of a DiscoveryConfig. |
| `displayName` | string | Display name (max 100 chars) |
| `errors` | `array<GooglePrivacyDlpV2Error>` | Output only. A stream of errors encountered when the config was activated. Repeated errors may result in the config automatically being paused. Output only field. Will return the last 100 errors. Whenever the config is modified this list will be cleared. |
| `inspectTemplates` | `array<string>` | Detection logic for profile generation. Not all template features are used by Discovery. FindingLimits, include_quote and exclude_info_types have no impact on Discovery. Multiple templates may be provided if there is data in multiple regions. At most one template must be specified per-region (including "global"). Each region is scanned using the applicable template. If no region-specific template is specified, but a "global" template is specified, it will be copied to that region and used instead. If no global or region-specific template is provided for a region with data, that region's data will not be scanned. For more information, see https://docs.cloud.google.com/sensitive-data-protection/docs/data-profiles#data-residency. |
| `lastRunTime` | string (google-datetime) | Output only. The timestamp of the last time this config was executed. |
| `name` | string | Output only. Unique resource name for the DiscoveryConfig, assigned by the service when the DiscoveryConfig is created, for example `projects/dlp-test-project/locations/global/discoveryConfigs/53234423`. |
| `orgConfig` | GooglePrivacyDlpV2OrgConfig | Only set when the parent is an org. |
| `otherCloudStartingLocation` | GooglePrivacyDlpV2OtherCloudDiscoveryStartingLocation | Must be set only when scanning other clouds. |
| `processingLocation` | GooglePrivacyDlpV2ProcessingLocation | Optional. Processing location configuration. Vertex AI dataset scanning will set processing_location.image_fallback_type to MultiRegionProcessing by default. |
| `status` | string enum | Required. A status for this configuration. Values: `STATUS_UNSPECIFIED`, `RUNNING`, `PAUSED`. |
| `targets` | `array<GooglePrivacyDlpV2DiscoveryTarget>` | Target to match against for determining what to scan and how frequently. |
| `updateTime` | string (google-datetime) | Output only. The last update timestamp of a DiscoveryConfig. |

### `GooglePrivacyDlpV2DiscoveryFileStoreConditions` fields

| Field | Type | Description |
|---|---|---|
| `cloudStorageConditions` | GooglePrivacyDlpV2DiscoveryCloudStorageConditions | Optional. Cloud Storage conditions. |
| `createdAfter` | string (google-datetime) | Optional. File store must have been created after this date. Used to avoid backfilling. |
| `minAge` | string (google-duration) | Optional. Minimum age a file store must have. If set, the value must be 1 hour or greater. |

### `GooglePrivacyDlpV2DiscoveryGenerationCadence` fields

| Field | Type | Description |
|---|---|---|
| `inspectTemplateModifiedCadence` | GooglePrivacyDlpV2DiscoveryInspectTemplateModifiedCadence | Governs when to update data profiles when the inspection rules defined by the `InspectTemplate` change. If not set, changing the template will not cause a data profile to update. |
| `refreshFrequency` | string enum | Frequency at which profiles should be updated, regardless of whether the underlying resource has changed. Defaults to never. Values: `UPDATE_FREQUENCY_UNSPECIFIED`, `UPDATE_FREQUENCY_NEVER`, `UPDATE_FREQUENCY_DAILY`, `UPDATE_FREQUENCY_MONTHLY`. |
| `schemaModifiedCadence` | GooglePrivacyDlpV2DiscoverySchemaModifiedCadence | Governs when to update data profiles when a schema is modified. |
| `tableModifiedCadence` | GooglePrivacyDlpV2DiscoveryTableModifiedCadence | Governs when to update data profiles when a table is modified. |

### `GooglePrivacyDlpV2DiscoveryInspectTemplateModifiedCadence` fields

| Field | Type | Description |
|---|---|---|
| `frequency` | string enum | How frequently data profiles can be updated when the template is modified. Defaults to never. Values: `UPDATE_FREQUENCY_UNSPECIFIED`, `UPDATE_FREQUENCY_NEVER`, `UPDATE_FREQUENCY_DAILY`, `UPDATE_FREQUENCY_MONTHLY`. |

### `GooglePrivacyDlpV2DiscoveryOtherCloudConditions` fields

| Field | Type | Description |
|---|---|---|
| `amazonS3BucketConditions` | GooglePrivacyDlpV2AmazonS3BucketConditions | Amazon S3 bucket conditions. |
| `minAge` | string (google-duration) | Minimum age a resource must be before Cloud DLP can profile it. Value must be 1 hour or greater. |

### `GooglePrivacyDlpV2DiscoveryOtherCloudFilter` fields

| Field | Type | Description |
|---|---|---|
| `collection` | GooglePrivacyDlpV2OtherCloudResourceCollection | A collection of resources for this filter to apply to. |
| `others` | GooglePrivacyDlpV2AllOtherResources | Optional. Catch-all. This should always be the last target in the list because anything above it will apply first. Should only appear once in a configuration. If none is specified, a default one will be added automatically. |
| `singleResource` | GooglePrivacyDlpV2OtherCloudSingleResourceReference | The resource to scan. Configs using this filter can only have one target (the target with this single resource reference). |

### `GooglePrivacyDlpV2DiscoveryOtherCloudGenerationCadence` fields

| Field | Type | Description |
|---|---|---|
| `inspectTemplateModifiedCadence` | GooglePrivacyDlpV2DiscoveryInspectTemplateModifiedCadence | Optional. Governs when to update data profiles when the inspection rules defined by the `InspectTemplate` change. If not set, changing the template will not cause a data profile to update. |
| `refreshFrequency` | string enum | Optional. Frequency to update profiles regardless of whether the underlying resource has changes. Defaults to never. Values: `UPDATE_FREQUENCY_UNSPECIFIED`, `UPDATE_FREQUENCY_NEVER`, `UPDATE_FREQUENCY_DAILY`, `UPDATE_FREQUENCY_MONTHLY`. |

### `GooglePrivacyDlpV2DiscoverySchemaModifiedCadence` fields

| Field | Type | Description |
|---|---|---|
| `frequency` | string enum | How frequently profiles may be updated when schemas are modified. Defaults to monthly. Values: `UPDATE_FREQUENCY_UNSPECIFIED`, `UPDATE_FREQUENCY_NEVER`, `UPDATE_FREQUENCY_DAILY`, `UPDATE_FREQUENCY_MONTHLY`. |
| `types` | `array<string enum>` | The type of events to consider when deciding if the table's schema has been modified and should have the profile updated. Defaults to NEW_COLUMNS. Values: `SCHEMA_MODIFICATION_UNSPECIFIED`, `SCHEMA_NEW_COLUMNS`, `SCHEMA_REMOVED_COLUMNS`. |

### `GooglePrivacyDlpV2DiscoveryStartingLocation` fields

| Field | Type | Description |
|---|---|---|
| `folderId` | string (int64) | The ID of the folder within an organization to be scanned. |
| `organizationId` | string (int64) | The ID of an organization to scan. |

### `GooglePrivacyDlpV2DiscoveryTableModifiedCadence` fields

| Field | Type | Description |
|---|---|---|
| `frequency` | string enum | How frequently data profiles can be updated when tables are modified. Defaults to never. Values: `UPDATE_FREQUENCY_UNSPECIFIED`, `UPDATE_FREQUENCY_NEVER`, `UPDATE_FREQUENCY_DAILY`, `UPDATE_FREQUENCY_MONTHLY`. |
| `types` | `array<string enum>` | The type of events to consider when deciding if the table has been modified and should have the profile updated. Defaults to MODIFIED_TIMESTAMP. Values: `TABLE_MODIFICATION_UNSPECIFIED`, `TABLE_MODIFIED_TIMESTAMP`. |

### `GooglePrivacyDlpV2DiscoveryTarget` fields

| Field | Type | Description |
|---|---|---|
| `bigQueryTarget` | GooglePrivacyDlpV2BigQueryDiscoveryTarget | BigQuery target for Discovery. The first target to match a table will be the one applied. |
| `cloudSqlTarget` | GooglePrivacyDlpV2CloudSqlDiscoveryTarget | Cloud SQL target for Discovery. The first target to match a table will be the one applied. |
| `cloudStorageTarget` | GooglePrivacyDlpV2CloudStorageDiscoveryTarget | Cloud Storage target for Discovery. The first target to match a table will be the one applied. |
| `otherCloudTarget` | GooglePrivacyDlpV2OtherCloudDiscoveryTarget | Other clouds target for discovery. The first target to match a resource will be the one applied. |
| `secretsTarget` | GooglePrivacyDlpV2SecretsDiscoveryTarget | Discovery target that looks for credentials and secrets stored in cloud resource metadata and reports them as vulnerabilities to Security Command Center. Only one target of this type is allowed. |
| `vertexDatasetTarget` | GooglePrivacyDlpV2VertexDatasetDiscoveryTarget | Vertex AI dataset target for Discovery. The first target to match a dataset will be the one applied. Note that discovery for Vertex AI can incur Cloud Storage Class B operation charges for storage.objects.get operations and retrieval fees. For more information, see Cloud Storage pricing (https://cloud.google.com/storage/pricing#price-tables). Note that discovery for Vertex AI dataset will not be able to scan images unless DiscoveryConfig.processing_location.image_fallback_location has multi_region_processing or global_processing configured. |

### `GooglePrivacyDlpV2DiscoveryVertexDatasetConditions` fields

| Field | Type | Description |
|---|---|---|
| `createdAfter` | string (google-datetime) | Vertex AI dataset must have been created after this date. Used to avoid backfilling. |
| `minAge` | string (google-duration) | Minimum age a Vertex AI dataset must have. If set, the value must be 1 hour or greater. |

### `GooglePrivacyDlpV2DiscoveryVertexDatasetFilter` fields

| Field | Type | Description |
|---|---|---|
| `collection` | GooglePrivacyDlpV2VertexDatasetCollection | A specific set of Vertex AI datasets for this filter to apply to. |
| `others` | GooglePrivacyDlpV2AllOtherResources | Catch-all. This should always be the last target in the list because anything above it will apply first. Should only appear once in a configuration. If none is specified, a default one will be added automatically. |
| `vertexDatasetResourceReference` | GooglePrivacyDlpV2VertexDatasetResourceReference | The dataset resource to scan. Targets including this can only include one target (the target with this dataset resource reference). |

### `GooglePrivacyDlpV2DiscoveryVertexDatasetGenerationCadence` fields

| Field | Type | Description |
|---|---|---|
| `inspectTemplateModifiedCadence` | GooglePrivacyDlpV2DiscoveryInspectTemplateModifiedCadence | Governs when to update data profiles when the inspection rules defined by the `InspectTemplate` change. If not set, changing the template will not cause a data profile to be updated. |
| `refreshFrequency` | string enum | If you set this field, profiles are refreshed at this frequency regardless of whether the underlying datasets have changed. Defaults to never. Values: `UPDATE_FREQUENCY_UNSPECIFIED`, `UPDATE_FREQUENCY_NEVER`, `UPDATE_FREQUENCY_DAILY`, `UPDATE_FREQUENCY_MONTHLY`. |

### `GooglePrivacyDlpV2DlpJob` fields

| Field | Type | Description |
|---|---|---|
| `actionDetails` | `array<GooglePrivacyDlpV2ActionDetails>` | Output only. Events that should occur after the job has completed. |
| `createTime` | string (google-datetime) | Output only. Time when the job was created. |
| `endTime` | string (google-datetime) | Output only. Time when the job finished. |
| `errors` | `array<GooglePrivacyDlpV2Error>` | Output only. A stream of errors encountered running the job. |
| `inspectDetails` | GooglePrivacyDlpV2InspectDataSourceDetails | Results from inspecting a data source. |
| `jobTriggerName` | string | Output only. If created by a job trigger, the resource name of the trigger that instantiated the job. |
| `lastModified` | string (google-datetime) | Output only. Time when the job was last modified by the system. |
| `name` | string | Output only. The server-assigned name. |
| `riskDetails` | GooglePrivacyDlpV2AnalyzeDataSourceRiskDetails | Results from analyzing risk of a data source. |
| `startTime` | string (google-datetime) | Output only. Time when the job started. |
| `state` | string enum | Output only. State of a job. Values: `JOB_STATE_UNSPECIFIED`, `PENDING`, `RUNNING`, `DONE`, `CANCELED`, `FAILED`, `ACTIVE`. |
| `type` | string enum | The type of job. Values: `DLP_JOB_TYPE_UNSPECIFIED`, `INSPECT_JOB`, `RISK_ANALYSIS_JOB`. `DLP_JOB_TYPE_UNSPECIFIED` defaults to `INSPECT_JOB`. |

### `GooglePrivacyDlpV2DocumentFallbackLocation` fields

| Field | Type | Description |
|---|---|---|
| `globalProcessing` | GooglePrivacyDlpV2GlobalProcessing | Processing occurs in the global region. |
| `multiRegionProcessing` | GooglePrivacyDlpV2MultiRegionProcessing | Processing occurs in a multi-region that contains the current region if available. |

### `GooglePrivacyDlpV2DocumentLocation` fields

| Field | Type | Description |
|---|---|---|
| `fileOffset` | string (int64) | Offset of the line, from the beginning of the file, where the finding is located. |

### `GooglePrivacyDlpV2Domain` fields

| Field | Type | Description |
|---|---|---|
| `category` | string enum | A domain category that this profile is related to. Values: `CATEGORY_UNSPECIFIED`, `AI`, `CODE`. |
| `signals` | `array<string enum>` | The collection of signals that influenced selection of the category. Values: `SIGNAL_UNSPECIFIED`, `MODEL`, `TEXT_EMBEDDING`, `EMBEDDING`, `VERTEX_PLUGIN`, `VECTOR_PLUGIN`, `SOURCE_CODE`, `SERVICE`. |

### `GooglePrivacyDlpV2EntityId` fields

| Field | Type | Description |
|---|---|---|
| `field` | GooglePrivacyDlpV2FieldId | Composite key indicating which field contains the entity identifier. |

### `GooglePrivacyDlpV2Error` fields

| Field | Type | Description |
|---|---|---|
| `details` | GoogleRpcStatus | Detailed error codes and messages. |
| `extraInfo` | string enum | Additional information about the error. Values: `ERROR_INFO_UNSPECIFIED`, `IMAGE_SCAN_UNAVAILABLE_IN_REGION`, `FILE_STORE_CLUSTER_UNSUPPORTED`. |
| `timestamps` | `array<string (google-datetime)>` | The times the error occurred. List includes the oldest timestamp and the last 9 timestamps. |

### `GooglePrivacyDlpV2ExcludeByHotword` fields

| Field | Type | Description |
|---|---|---|
| `hotwordRegex` | GooglePrivacyDlpV2Regex | Regular expression pattern defining what qualifies as a hotword. |
| `proximity` | GooglePrivacyDlpV2Proximity | Range of characters within which the entire hotword must reside. The total length of the window cannot exceed 1000 characters. The windowBefore property in proximity should be set to 1 if the hotword needs to be included in a column header. |

### `GooglePrivacyDlpV2ExcludeByImageFindings` fields

| Field | Type | Description |
|---|---|---|
| `imageContainmentType` | GooglePrivacyDlpV2ImageContainmentType | Specifies the required spatial relationship between the bounding boxes of the target finding and the context infoType findings. |
| `infoTypes` | `array<GooglePrivacyDlpV2InfoType>` | A list of image-supported infoTypes—excluding document infoTypes (https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference#documents)—to be used as context for the exclusion rule. A finding is excluded if its bounding box has the specified spatial relationship (defined by `image_containment_type`) with a finding of an infoType in this list. For example, if `InspectionRuleSet.info_types` includes `OBJECT_TYPE/PERSON` and this `exclusion_rule` specifies `info_types` as `OBJECT_TYPE/PERSON/PASSPORT` with `image_containment_type` set to `encloses`, then `OBJECT_TYPE/PERSON` findings will be excluded if they are fully contained within the bounding box of an `OBJECT_TYPE/PERSON/PASSPORT` finding. |

### `GooglePrivacyDlpV2ExcludeInfoTypes` fields

| Field | Type | Description |
|---|---|---|
| `infoTypes` | `array<GooglePrivacyDlpV2InfoType>` | InfoType list in ExclusionRule rule drops a finding when it overlaps or contained within with a finding of an infoType from this list. For example, for `InspectionRuleSet.info_types` containing "PHONE_NUMBER"` and `exclusion_rule` containing `exclude_info_types.info_types\` with "EMAIL_ADDRESS" the phone number findings are dropped if they overlap with EMAIL_ADDRESS finding. That leads to "555-222-2222@example.org" to generate only a single finding, namely email address. |

### `GooglePrivacyDlpV2ExclusionRule` fields

| Field | Type | Description |
|---|---|---|
| `dictionary` | GooglePrivacyDlpV2Dictionary | Dictionary which defines the rule. |
| `excludeByHotword` | GooglePrivacyDlpV2ExcludeByHotword | Drop if the hotword rule is contained in the proximate context. For tabular data, the context includes the column name. |
| `excludeByImageFindings` | GooglePrivacyDlpV2ExcludeByImageFindings | Exclude findings based on image containment rules. For example, exclude an image finding if it overlaps with another image finding. |
| `excludeInfoTypes` | GooglePrivacyDlpV2ExcludeInfoTypes | Set of infoTypes for which findings would affect this rule. |
| `matchingType` | string enum | How the rule is applied, see MatchingType documentation for details. Values: `MATCHING_TYPE_UNSPECIFIED`, `MATCHING_TYPE_FULL_MATCH`, `MATCHING_TYPE_PARTIAL_MATCH`, `MATCHING_TYPE_INVERSE_MATCH`, `MATCHING_TYPE_RULE_SPECIFIC`. |
| `regex` | GooglePrivacyDlpV2Regex | Regular expression which defines the rule. |

### `GooglePrivacyDlpV2Export` fields

| Field | Type | Description |
|---|---|---|
| `profileTable` | GooglePrivacyDlpV2BigQueryTable | Store all profiles to BigQuery. \* The system will create a new dataset and table for you if none are are provided. The dataset will be named `sensitive_data_protection_discovery` and table will be named `discovery_profiles`. This table will be placed in the same project as the container project running the scan. After the first profile is generated and the dataset and table are created, the discovery scan configuration will be updated with the dataset and table names. \* See Analyze data profiles stored in BigQuery (https://docs.cloud.google.com/sensitive-data-protection/docs/analyze-data-profiles). \* See Sample queries for your BigQuery table (https://docs.cloud.google.com/sensitive-data-protection/docs/analyze-data-profiles#sample_sql_queries). \* Data is inserted using streaming insert (https://cloud.google.com/blog/products/bigquery/life-of-a-bigquery-streaming-insert) and so data may be in the buffer for a period of time after the profile has finished. \* The Pub/Sub notification is sent before the streaming buffer is guaranteed to be written, so data may not be instantly visible to queries by the time your topic receives the Pub/Sub notification. \* The best practice is to use the same table for an entire organization so that you can take advantage of the provided Data Studio reports (https://docs.cloud.google.com/sensitive-data-protection/docs/analyze-data-profiles#use_a_premade_report). If you use VPC Service Controls to define security perimeters, then you must use a separate table for each boundary. |
| `sampleFindingsTable` | GooglePrivacyDlpV2BigQueryTable | Store sample data profile findings in an existing table or a new table in an existing dataset. Each regeneration will result in new rows in BigQuery. Data is inserted using streaming insert (https://cloud.google.com/blog/products/bigquery/life-of-a-bigquery-streaming-insert) and so data may be in the buffer for a period of time after the profile has finished. |

### `GooglePrivacyDlpV2Expressions` fields

| Field | Type | Description |
|---|---|---|
| `conditions` | GooglePrivacyDlpV2Conditions | Conditions to apply to the expression. |
| `logicalOperator` | string enum | The operator to apply to the result of conditions. Default and currently only supported value is `AND`. Values: `LOGICAL_OPERATOR_UNSPECIFIED`, `AND`. |

### `GooglePrivacyDlpV2FieldId` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name describing the field. |

### `GooglePrivacyDlpV2FieldTransformation` fields

| Field | Type | Description |
|---|---|---|
| `condition` | GooglePrivacyDlpV2RecordCondition | Only apply the transformation if the condition evaluates to true for the given `RecordCondition`. The conditions are allowed to reference fields that are not used in the actual transformation. Example Use Cases: - Apply a different bucket transformation to an age column if the zip code column for the same record is within a specific range. - Redact a field if the date of birth field is greater than 85. |
| `fields` | `array<GooglePrivacyDlpV2FieldId>` | Required. Input field(s) to apply the transformation to. When you have columns that reference their position within a list, omit the index from the FieldId. FieldId name matching ignores the index. For example, instead of "contact.nums\[0\].type", use "contact.nums.type". |
| `infoTypeTransformations` | GooglePrivacyDlpV2InfoTypeTransformations | Treat the contents of the field as free text, and selectively transform content that matches an `InfoType`. |
| `primitiveTransformation` | GooglePrivacyDlpV2PrimitiveTransformation | Apply the transformation to the entire field. |

### `GooglePrivacyDlpV2FileClusterSummary` fields

| Field | Type | Description |
|---|---|---|
| `dataRiskLevel` | GooglePrivacyDlpV2DataRiskLevel | The data risk level of this cluster. RISK_LOW if nothing has been scanned. |
| `errors` | `array<GooglePrivacyDlpV2Error>` | A list of errors detected while scanning this cluster. The list is truncated to 10 per cluster. |
| `fileClusterType` | GooglePrivacyDlpV2FileClusterType | The file cluster type. |
| `fileExtensionsScanned` | `array<GooglePrivacyDlpV2FileExtensionInfo>` | A sample of file types scanned in this cluster. Empty if no files were scanned. File extensions can be derived from the file name or the file content. |
| `fileExtensionsSeen` | `array<GooglePrivacyDlpV2FileExtensionInfo>` | A sample of file types seen in this cluster. Empty if no files were seen. File extensions can be derived from the file name or the file content. |
| `fileStoreInfoTypeSummaries` | `array<GooglePrivacyDlpV2FileStoreInfoTypeSummary>` | InfoTypes detected in this cluster. |
| `noFilesExist` | boolean | True if no files exist in this cluster. If the file store had more files than could be listed, this will be false even if no files for this cluster were seen and file_extensions_seen is empty. |
| `sensitivityScore` | GooglePrivacyDlpV2SensitivityScore | The sensitivity score of this cluster. The score will be SENSITIVITY_LOW if nothing has been scanned. |

### `GooglePrivacyDlpV2FileClusterType` fields

| Field | Type | Description |
|---|---|---|
| `cluster` | string enum | Cluster type. Values: `CLUSTER_UNSPECIFIED`, `CLUSTER_UNKNOWN`, `CLUSTER_TEXT`, `CLUSTER_STRUCTURED_DATA`, `CLUSTER_SOURCE_CODE`, `CLUSTER_RICH_DOCUMENT`, `CLUSTER_IMAGE`, `CLUSTER_ARCHIVE`, `CLUSTER_MULTIMEDIA`, `CLUSTER_EXECUTABLE`, `CLUSTER_AI_MODEL`. |

### `GooglePrivacyDlpV2FileExtensionInfo` fields

| Field | Type | Description |
|---|---|---|
| `fileExtension` | string | The file extension if set. (aka .pdf, .jpg, .txt) |

## Notes

- Generated from the Discovery document(s) v2 of `dlp` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/dlp.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v2 (revision 20261031) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dlp.v2.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Adapted from the Discovery document: the `customAlphabet` description of `GooglePrivacyDlpV2CryptoReplaceFfxFpeConfig` gives the allowed characters as one double-backtick code span that itself contains a backtick (U+0060); the table writes the same characters in the same order as two code spans with the backtick named in words between them, so that the table cell renders.
- Corrected from the source proto: Discovery dropped the `<bucket>` and `<path>` placeholders of the Cloud Storage URL format in the `FileSet.url` and `CloudStorageFileSet.url` descriptions (shown as `gs:///`); in google/privacy/dlp/v2/storage.proto (googleapis commit 97f6460, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/privacy/dlp/v2/storage.proto) it is `gs://<bucket>/<path>`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GooglePrivacyDlpV2Action.publishFindingsToCloudDataCatalog` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Use publish_findings_to_dataplex_catalog to publish findings to Dataplex Universal Catalog." REST JSON field name of the replacement (a separate field with its own type; see its row): `publishFindingsToDataplexCatalog` (`publish_findings_to_dataplex_catalog` in the description).
- Deprecated: `GooglePrivacyDlpV2ConversationMessage.content` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use `message_parts` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `messageParts` (`message_parts` in the description).
- Deprecated: `GooglePrivacyDlpV2CreateDeidentifyTemplateRequest.locationId` (its Discovery description). Replacement or status stated in the description: "This field has no effect."
- Deprecated: `GooglePrivacyDlpV2CreateDlpJobRequest.locationId` (its Discovery description). Replacement or status stated in the description: "This field has no effect."
- Deprecated: `GooglePrivacyDlpV2CreateInspectTemplateRequest.locationId` (its Discovery description). Replacement or status stated in the description: "This field has no effect."
- Deprecated: `GooglePrivacyDlpV2CreateJobTriggerRequest.locationId` (its Discovery description). Replacement or status stated in the description: "This field has no effect."
- Deprecated: `GooglePrivacyDlpV2CreateStoredInfoTypeRequest.locationId` (its Discovery description). Replacement or status stated in the description: "This field has no effect."
- Deprecated: `GooglePrivacyDlpV2DataProfileConfigSnapshot.dataProfileJob` (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `GooglePrivacyDlpV2DeidentifyContentRequest.locationId` (its Discovery description). Replacement or status stated in the description: "This field has no effect."
- Source: https://dlp.googleapis.com/$discovery/rest?version=v2 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
