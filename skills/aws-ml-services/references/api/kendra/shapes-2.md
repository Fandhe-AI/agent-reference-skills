---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kendra/service/2019-02-03/kendra-2019-02-03.json
---

# AWSKendraFrontendService data types (kendra) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `kendra`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kendra/service/2019-02-03/kendra-2019-02-03.json#L16229-L16239 (shape `WarningCode`, lines 16229-16239 of the model file, verbatim):

```json
    "com.amazonaws.kendra#WarningCode": {
      "type": "enum",
      "members": {
        "QUERY_LANGUAGE_INVALID_SYNTAX": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "QUERY_LANGUAGE_INVALID_SYNTAX"
          }
        }
      }
    },
```

## Options / Props

### AdditionalResultAttribute

- Kind: structure
- An attribute returned from an index query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..2048 | The key that identifies the attribute. |
| `ValueType` | [AdditionalResultAttributeValueType](shapes-1.md#additionalresultattributevaluetype) | yes |  | The data type of the `Value` property. |
| `Value` | [AdditionalResultAttributeValue](shapes-2.md#additionalresultattributevalue) | yes |  | An object that contains the attribute value. |

### AdditionalResultAttributeValue

- Kind: structure
- An attribute returned with a document from a search.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TextWithHighlightsValue` | [TextWithHighlights](shapes-2.md#textwithhighlights) | no |  | The text associated with the attribute and information about the highlight to apply to the text. |

### AlfrescoConfiguration

- Kind: structure
- Provides the configuration information to connect to Alfresco as your data source.<br>Note:<br>Support for `AlfrescoConfiguration` ended May 2023. We recommend migrating to or using the Alfresco data source template schema / [TemplateConfiguration](https://docs.aws.amazon.com/kendra/latest/APIReference/API_TemplateConfiguration.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SiteUrl` | string | yes | length 1..2048; pattern `^https:\/\/[a-zA-Z0-9_\-\.]+$` | The URL of the Alfresco site. For example, https://hostname:8080. |
| `SiteId` | string | yes | length 1..128; pattern `^[A-Za-z0-9-]+$` | The identifier of the Alfresco site. For example, my-site. |
| `SecretArn` | string | yes | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an Secrets Manager secret that contains the key-value pairs required to connect to your Alfresco data source. The secret must contain a JSON structure with the following keys:<br>- username—The user name of the Alfresco account.<br>- password—The password of the Alfresco account. |
| `SslCertificateS3Path` | [S3Path](shapes-2.md#s3path) | yes |  | The path to the SSL certificate stored in an Amazon S3 bucket. You use this to connect to Alfresco if you require a secure SSL connection.<br>You can simply generate a self-signed X509 certificate on any computer using OpenSSL. For an example of using OpenSSL to create an X509 certificate, see [Create and sign an X509 certificate](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/configuring-https-ssl.html). |
| `CrawlSystemFolders` | boolean | no | model default `false` | `TRUE` to index shared files. |
| `CrawlComments` | boolean | no | model default `false` | `TRUE` to index comments of blogs and other content. |
| `EntityFilter` | list<[AlfrescoEntity](shapes-1.md#alfrescoentity)> | no | length 1..3 | Specify whether to index document libraries, wikis, or blogs. You can specify one or more of these options. |
| `DocumentLibraryFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map attributes or field names of Alfresco document libraries to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Alfresco fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Alfresco data source field names must exist in your Alfresco custom metadata. |
| `BlogFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map attributes or field names of Alfresco blogs to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Alfresco fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Alfresco data source field names must exist in your Alfresco custom metadata. |
| `WikiFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map attributes or field names of Alfresco wikis to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Alfresco fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Alfresco data source field names must exist in your Alfresco custom metadata. |
| `InclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to include certain files in your Alfresco data source. Files that match the patterns are included in the index. Files that don't match the patterns are excluded from the index. If a file matches both an inclusion pattern and an exclusion pattern, the exclusion pattern takes precedence and the file isn't included in the index. |
| `ExclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to exclude certain files in your Alfresco data source. Files that match the patterns are excluded from the index. Files that don't match the patterns are included in the index. If a file matches both an inclusion pattern and an exclusion pattern, the exclusion pattern takes precedence and the file isn't included in the index. |
| `VpcConfiguration` | [DataSourceVpcConfiguration](shapes-1.md#datasourcevpcconfiguration) | no |  | Configuration information for an Amazon Virtual Private Cloud to connect to your Alfresco. For more information, see [Configuring a VPC](https://docs.aws.amazon.com/kendra/latest/dg/vpc-configuration.html). |

### AttributeSuggestionsDescribeConfig

- Kind: structure
- Gets information on the configuration of document fields/attributes that you want to base query suggestions on. To change your configuration, use [AttributeSuggestionsUpdateConfig](https://docs.aws.amazon.com/kendra/latest/dg/API_AttributeSuggestionsUpdateConfig.html) and then call [UpdateQuerySuggestionsConfig](https://docs.aws.amazon.com/kendra/latest/dg/API_UpdateQuerySuggestionsConfig.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SuggestableConfigList` | list<[SuggestableConfig](shapes-2.md#suggestableconfig)> | no |  | The list of fields/attributes that you want to set as suggestible for query suggestions. |
| `AttributeSuggestionsMode` | [AttributeSuggestionsMode](shapes-1.md#attributesuggestionsmode) | no |  | The mode is set to either `ACTIVE` or `INACTIVE`. If the `Mode` for query history is set to `ENABLED` when calling [UpdateQuerySuggestionsConfig](https://docs.aws.amazon.com/kendra/latest/dg/API_UpdateQuerySuggestionsConfig.html) and `AttributeSuggestionsMode` to use fields/attributes is set to `ACTIVE`, and you haven't set your `SuggestionTypes` preference to `DOCUMENT_ATTRIBUTES`, then Amazon Kendra uses the query history. |

### AttributeSuggestionsGetConfig

- Kind: structure
- Provides the configuration information for the document fields/attributes that you want to base query suggestions on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SuggestionAttributes` | list<string> | no | length 1..100 | The list of document field/attribute keys or field names to use for query suggestions. If the content within any of the fields match what your user starts typing as their query, then the field content is returned as a query suggestion. |
| `AdditionalResponseAttributes` | list<string> | no | length 1..100 | The list of additional document field/attribute keys or field names to include in the response. You can use additional fields to provide extra information in the response. Additional fields are not used to based suggestions on. |
| `AttributeFilter` | [AttributeFilter](shapes-1.md#attributefilter) | no |  | Filters the search results based on document fields/attributes. |
| `UserContext` | [UserContext](shapes-2.md#usercontext) | no |  | Applies user context filtering so that only users who are given access to certain documents see these document in their search results. |

### AttributeSuggestionsUpdateConfig

- Kind: structure
- Updates the configuration information for the document fields/attributes that you want to base query suggestions on.<br>To deactivate using documents fields for query suggestions, set the mode to `INACTIVE`. You must also set `SuggestionTypes` as either `QUERY` or `DOCUMENT_ATTRIBUTES` and then call [GetQuerySuggestions](https://docs.aws.amazon.com/kendra/latest/dg/API_GetQuerySuggestions.html). If you set to `QUERY`, then Amazon Kendra uses the query history to base suggestions on. If you set to `DOCUMENT_ATTRIBUTES`, then Amazon Kendra uses the contents of document fields to base suggestions on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SuggestableConfigList` | list<[SuggestableConfig](shapes-2.md#suggestableconfig)> | no |  | The list of fields/attributes that you want to set as suggestible for query suggestions. |
| `AttributeSuggestionsMode` | [AttributeSuggestionsMode](shapes-1.md#attributesuggestionsmode) | no |  | You can set the mode to `ACTIVE` or `INACTIVE`. You must also set `SuggestionTypes` as either `QUERY` or `DOCUMENT_ATTRIBUTES` and then call [GetQuerySuggestions](https://docs.aws.amazon.com/kendra/latest/dg/API_GetQuerySuggestions.html). If `Mode` to use query history is set to `ENABLED` when calling [UpdateQuerySuggestionsConfig](https://docs.aws.amazon.com/kendra/latest/dg/API_UpdateQuerySuggestionsConfig.html) and `AttributeSuggestionsMode` to use fields/attributes is set to `ACTIVE`, and you haven't set your `SuggestionTypes` preference to `DOCUMENT_ATTRIBUTES`, then Amazon Kendra uses the query history. |

### CollapseConfiguration

- Kind: structure
- Specifies how to group results by document attribute value, and how to display them collapsed/expanded under a designated primary document for each group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentAttributeKey` | string | yes | length 1..200; pattern `^[a-zA-Z0-9_][a-zA-Z0-9_-]*$` | The document attribute used to group search results. You can use any attribute that has the `Sortable` flag set to true. You can also sort by any of the following built-in attributes:"\_category","\_created_at", "\_last_updated_at", "\_version", "\_view_count". |
| `SortingConfigurations` | list<[SortingConfiguration](shapes-2.md#sortingconfiguration)> | no | length 1.. | A prioritized list of document attributes/fields that determine the primary document among those in a collapsed group. |
| `MissingAttributeKeyStrategy` | [MissingAttributeKeyStrategy](shapes-1.md#missingattributekeystrategy) | no |  | Specifies the behavior for documents without a value for the collapse attribute.<br>Amazon Kendra offers three customization options:<br>- Choose to `COLLAPSE` all documents with null or missing values in one group. This is the default configuration.<br>- Choose to `IGNORE` documents with null or missing values. Ignored documents will not appear in query results.<br>- Choose to `EXPAND` each document with a null or missing value into a group of its own. |
| `Expand` | boolean | no | model default `false` | Specifies whether to expand the collapsed results. |
| `ExpandConfiguration` | [ExpandConfiguration](shapes-1.md#expandconfiguration) | no |  | Provides configuration information to customize expansion options for a collapsed group. |

### CollapsedResultDetail

- Kind: structure
- Provides details about a collapsed group of search results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentAttribute` | [DocumentAttribute](shapes-1.md#documentattribute) | yes |  | The value of the document attribute that results are collapsed on. |
| `ExpandedResults` | list<[ExpandedResultItem](shapes-2.md#expandedresultitem)> | no |  | A list of results in the collapsed group. |

### DataSourceConfiguration

- Kind: structure
- Provides the configuration information for an Amazon Kendra data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Configuration` | [S3DataSourceConfiguration](shapes-2.md#s3datasourceconfiguration) | no |  | Provides the configuration information to connect to an Amazon S3 bucket as your data source.<br>Note:<br>Amazon Kendra now supports an upgraded Amazon S3 connector.<br>You must now use the [TemplateConfiguration](https://docs.aws.amazon.com/kendra/latest/APIReference/API_TemplateConfiguration.html) object instead of the `S3DataSourceConfiguration` object to configure your connector.<br>Connectors configured using the older console and API architecture will continue to function as configured. However, you won't be able to edit or update them. If you want to edit or update your connector configuration, you must create a new connector.<br>We recommended migrating your connector workflow to the upgraded version. Support for connectors configured using the older architecture is scheduled to end by June 2024. |
| `SharePointConfiguration` | [SharePointConfiguration](shapes-2.md#sharepointconfiguration) | no |  | Provides the configuration information to connect to Microsoft SharePoint as your data source. |
| `DatabaseConfiguration` | [DatabaseConfiguration](shapes-2.md#databaseconfiguration) | no |  | Provides the configuration information to connect to a database as your data source. |
| `SalesforceConfiguration` | [SalesforceConfiguration](shapes-2.md#salesforceconfiguration) | no |  | Provides the configuration information to connect to Salesforce as your data source. |
| `OneDriveConfiguration` | [OneDriveConfiguration](shapes-2.md#onedriveconfiguration) | no |  | Provides the configuration information to connect to Microsoft OneDrive as your data source. |
| `ServiceNowConfiguration` | [ServiceNowConfiguration](shapes-2.md#servicenowconfiguration) | no |  | Provides the configuration information to connect to ServiceNow as your data source. |
| `ConfluenceConfiguration` | [ConfluenceConfiguration](shapes-1.md#confluenceconfiguration) | no |  | Provides the configuration information to connect to Confluence as your data source. |
| `GoogleDriveConfiguration` | [GoogleDriveConfiguration](shapes-1.md#googledriveconfiguration) | no |  | Provides the configuration information to connect to Google Drive as your data source. |
| `WebCrawlerConfiguration` | [WebCrawlerConfiguration](shapes-2.md#webcrawlerconfiguration) | no |  |  |
| `WorkDocsConfiguration` | [WorkDocsConfiguration](shapes-2.md#workdocsconfiguration) | no |  | Provides the configuration information to connect to WorkDocs as your data source. |
| `FsxConfiguration` | [FsxConfiguration](shapes-1.md#fsxconfiguration) | no |  | Provides the configuration information to connect to Amazon FSx as your data source.<br>Note:<br>Amazon Kendra now supports an upgraded Amazon FSx Windows connector.<br>You must now use the [TemplateConfiguration](https://docs.aws.amazon.com/kendra/latest/APIReference/API_TemplateConfiguration.html) object instead of the `FsxConfiguration` object to configure your connector.<br>Connectors configured using the older console and API architecture will continue to function as configured. However, you won't be able to edit or update them. If you want to edit or update your connector configuration, you must create a new connector.<br>We recommended migrating your connector workflow to the upgraded version. Support for connectors configured using the older architecture is scheduled to end by June 2024. |
| `SlackConfiguration` | [SlackConfiguration](shapes-2.md#slackconfiguration) | no |  | Provides the configuration information to connect to Slack as your data source.<br>Note:<br>Amazon Kendra now supports an upgraded Slack connector.<br>You must now use the [TemplateConfiguration](https://docs.aws.amazon.com/kendra/latest/APIReference/API_TemplateConfiguration.html) object instead of the `SlackConfiguration` object to configure your connector.<br>Connectors configured using the older console and API architecture will continue to function as configured. However, you won't be able to edit or update them. If you want to edit or update your connector configuration, you must create a new connector.<br>We recommended migrating your connector workflow to the upgraded version. Support for connectors configured using the older architecture is scheduled to end by June 2024. |
| `BoxConfiguration` | [BoxConfiguration](shapes-1.md#boxconfiguration) | no |  | Provides the configuration information to connect to Box as your data source. |
| `QuipConfiguration` | [QuipConfiguration](shapes-2.md#quipconfiguration) | no |  | Provides the configuration information to connect to Quip as your data source. |
| `JiraConfiguration` | [JiraConfiguration](shapes-1.md#jiraconfiguration) | no |  | Provides the configuration information to connect to Jira as your data source. |
| `GitHubConfiguration` | [GitHubConfiguration](shapes-2.md#githubconfiguration) | no |  | Provides the configuration information to connect to GitHub as your data source.<br>Note:<br>Amazon Kendra now supports an upgraded GitHub connector.<br>You must now use the [TemplateConfiguration](https://docs.aws.amazon.com/kendra/latest/APIReference/API_TemplateConfiguration.html) object instead of the `GitHubConfiguration` object to configure your connector.<br>Connectors configured using the older console and API architecture will continue to function as configured. However, you won’t be able to edit or update them. If you want to edit or update your connector configuration, you must create a new connector.<br>We recommended migrating your connector workflow to the upgraded version. Support for connectors configured using the older architecture is scheduled to end by June 2024. |
| `AlfrescoConfiguration` | [AlfrescoConfiguration](shapes-2.md#alfrescoconfiguration) | no | deprecated: Deprecated AlfrescoConfiguration in favor of TemplateConfiguration | Provides the configuration information to connect to Alfresco as your data source.<br>Note:<br>Support for `AlfrescoConfiguration` ended May 2023. We recommend migrating to or using the Alfresco data source template schema / [TemplateConfiguration](https://docs.aws.amazon.com/kendra/latest/APIReference/API_TemplateConfiguration.html) API. |
| `TemplateConfiguration` | [TemplateConfiguration](shapes-2.md#templateconfiguration) | no |  | Provides a template for the configuration information to connect to your data source. |

### DatabaseConfiguration

- Kind: structure
- Provides the configuration information to an [Amazon Kendra supported database](https://docs.aws.amazon.com/kendra/latest/dg/data-source-database.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseEngineType` | [DatabaseEngineType](shapes-1.md#databaseenginetype) | yes |  | The type of database engine that runs the database. |
| `ConnectionConfiguration` | [ConnectionConfiguration](shapes-1.md#connectionconfiguration) | yes |  | Configuration information that's required to connect to a database. |
| `VpcConfiguration` | [DataSourceVpcConfiguration](shapes-1.md#datasourcevpcconfiguration) | no |  |  |
| `ColumnConfiguration` | [ColumnConfiguration](shapes-1.md#columnconfiguration) | yes |  | Information about where the index should get the document information from the database. |
| `AclConfiguration` | [AclConfiguration](shapes-1.md#aclconfiguration) | no |  | Information about the database column that provides information for user context filtering. |
| `SqlConfiguration` | [SqlConfiguration](shapes-2.md#sqlconfiguration) | no |  | Provides information about how Amazon Kendra uses quote marks around SQL identifiers when querying a database data source. |

### Document

- Kind: structure
- A document in an index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..2048 | A identifier of the document in the index.<br>Note, each document ID must be unique per index. You cannot create a data source to index your documents with their unique IDs and then use the `BatchPutDocument` API to index the same documents, or vice versa. You can delete a data source and then use the `BatchPutDocument` API to index the same documents, or vice versa. |
| `Title` | string | no |  | The title of the document. |
| `Blob` | blob | no |  | The contents of the document.<br>Documents passed to the `Blob` parameter must be base64 encoded. Your code might not need to encode the document file bytes if you're using an Amazon Web Services SDK to call Amazon Kendra APIs. If you are calling the Amazon Kendra endpoint directly using REST, you must base64 encode the contents before sending. |
| `S3Path` | [S3Path](shapes-2.md#s3path) | no |  |  |
| `Attributes` | list<[DocumentAttribute](shapes-1.md#documentattribute)> | no |  | Custom attributes to apply to the document. Use the custom attributes to provide additional information for searching, to provide facets for refining searches, and to provide additional information in the query response.<br>For example, 'DataSourceId' and 'DataSourceSyncJobId' are custom attributes that provide information on the synchronization of documents running on a data source. Note, 'DataSourceSyncJobId' could be an optional custom attribute as Amazon Kendra will use the ID of a running sync job. |
| `AccessControlList` | list<[Principal](shapes-2.md#principal)> | no |  | Information on principals (users and/or groups) and which documents they should have access to. This is useful for user context filtering, where search results are filtered based on the user or their group access to documents. |
| `HierarchicalAccessControlList` | list<[HierarchicalPrincipal](shapes-2.md#hierarchicalprincipal)> | no | length 1..30 | The list of [principal](https://docs.aws.amazon.com/kendra/latest/dg/API_Principal.html) lists that define the hierarchy for which documents users should have access to. |
| `ContentType` | [ContentType](shapes-1.md#contenttype) | no |  | The file type of the document in the `Blob` field.<br>If you want to index snippets or subsets of HTML documents instead of the entirety of the HTML documents, you must add the `HTML` start and closing tags (`<HTML>content</HTML>`) around the content. |
| `AccessControlConfigurationId` | string | no | length 1..36; pattern `^[a-zA-Z0-9-]+$` | The identifier of the access control configuration that you want to apply to the document. |

### DocumentMetadataConfiguration

- Kind: structure
- Specifies the properties, such as relevance tuning and searchability, of an index field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..30 | The name of the index field. |
| `Type` | [DocumentAttributeValueType](shapes-1.md#documentattributevaluetype) | yes |  | The data type of the index field. |
| `Relevance` | [Relevance](shapes-2.md#relevance) | no |  | Provides tuning parameters to determine how the field affects the search results. |
| `Search` | [Search](shapes-2.md#search) | no |  | Provides information about how the field is used during a search. |

### DocumentRelevanceConfiguration

- Kind: structure
- Overrides the document relevance properties of a custom index field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..30 | The name of the index field. |
| `Relevance` | [Relevance](shapes-2.md#relevance) | yes |  | Provides information for tuning the relevance of a field in a search. When a query includes terms that match the field, the results are given a boost in the response based on these tuning parameters. |

### ExpandedResultItem

- Kind: structure
- A single expanded result in a collapsed group of search results.<br>An expanded result item contains information about an expanded result document within a collapsed group of search results. This includes the original location of the document, a list of attributes assigned to the document, and relevant text from the document that satisfies the query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..73 | The identifier for the expanded result. |
| `DocumentId` | string | no | length 1..2048 | The idenitifier of the document. |
| `DocumentTitle` | [TextWithHighlights](shapes-2.md#textwithhighlights) | no |  |  |
| `DocumentExcerpt` | [TextWithHighlights](shapes-2.md#textwithhighlights) | no |  |  |
| `DocumentURI` | string | no | length 1..2048; pattern `^(https?\|ftp\|file):\/\/([^\s]*)$` | The URI of the original location of the document. |
| `DocumentAttributes` | list<[DocumentAttribute](shapes-1.md#documentattribute)> | no |  | An array of document attributes assigned to a document in the search results. For example, the document author ("\_author") or the source URI ("\_source_uri") of the document. |

### ExperienceConfiguration

- Kind: structure
- Provides the configuration information for your Amazon Kendra experience. This includes the data source IDs and/or FAQ IDs, and user or group information to grant access to your Amazon Kendra experience.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContentSourceConfiguration` | [ContentSourceConfiguration](shapes-1.md#contentsourceconfiguration) | no |  | The identifiers of your data sources and FAQs. Or, you can specify that you want to use documents indexed via the `BatchPutDocument` API. This is the content you want to use for your Amazon Kendra experience. |
| `UserIdentityConfiguration` | [UserIdentityConfiguration](shapes-2.md#useridentityconfiguration) | no |  | The IAM Identity Center field name that contains the identifiers of your users, such as their emails. |

### FeaturedResultsItem

- Kind: structure
- A single featured result item. A featured result is displayed at the top of the search results page, placed above all other results for certain queries. If there's an exact match of a query, then certain documents are featured in the search results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..73 | The identifier of the featured result. |
| `Type` | [QueryResultType](shapes-1.md#queryresulttype) | no |  | The type of document within the featured result response. For example, a response could include a question-answer type that's relevant to the query. |
| `AdditionalAttributes` | list<[AdditionalResultAttribute](shapes-2.md#additionalresultattribute)> | no |  | One or more additional attributes associated with the featured result. |
| `DocumentId` | string | no | length 1..2048 | The identifier of the featured document. |
| `DocumentTitle` | [TextWithHighlights](shapes-2.md#textwithhighlights) | no |  |  |
| `DocumentExcerpt` | [TextWithHighlights](shapes-2.md#textwithhighlights) | no |  |  |
| `DocumentURI` | string | no | length 1..2048; pattern `^(https?\|ftp\|file):\/\/([^\s]*)$` | The source URI location of the featured document. |
| `DocumentAttributes` | list<[DocumentAttribute](shapes-1.md#documentattribute)> | no |  | An array of document attributes assigned to a featured document in the search results. For example, the document author (`_author`) or the source URI (`_source_uri`) of the document. |
| `FeedbackToken` | string | no | length 1..2048; pattern `^\P{C}*.\P{C}*$` | A token that identifies a particular featured result from a particular query. Use this token to provide click-through feedback for the result. For more information, see [Submitting feedback](https://docs.aws.amazon.com/kendra/latest/dg/submitting-feedback.html). |

### GitHubConfiguration

- Kind: structure
- Provides the configuration information to connect to GitHub as your data source.<br>Note:<br>Amazon Kendra now supports an upgraded GitHub connector.<br>You must now use the [TemplateConfiguration](https://docs.aws.amazon.com/kendra/latest/APIReference/API_TemplateConfiguration.html) object instead of the `GitHubConfiguration` object to configure your connector.<br>Connectors configured using the older console and API architecture will continue to function as configured. However, you won’t be able to edit or update them. If you want to edit or update your connector configuration, you must create a new connector.<br>We recommended migrating your connector workflow to the upgraded version. Support for connectors configured using the older architecture is scheduled to end by June 2024.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SaaSConfiguration` | [SaaSConfiguration](shapes-2.md#saasconfiguration) | no |  | Configuration information to connect to GitHub Enterprise Cloud (SaaS). |
| `OnPremiseConfiguration` | [OnPremiseConfiguration](shapes-2.md#onpremiseconfiguration) | no |  | Configuration information to connect to GitHub Enterprise Server (on premises). |
| `Type` | [Type](shapes-2.md#type) | no |  | The type of GitHub service you want to connect to—GitHub Enterprise Cloud (SaaS) or GitHub Enterprise Server (on premises). |
| `SecretArn` | string | yes | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an Secrets Manager secret that contains the key-value pairs required to connect to your GitHub. The secret must contain a JSON structure with the following keys:<br>- personalToken—The access token created in GitHub. For more information on creating a token in GitHub, see [Using a GitHub data source](https://docs.aws.amazon.com/kendra/latest/dg/data-source-github.html). |
| `UseChangeLog` | boolean | no | model default `false` | `TRUE` to use the GitHub change log to determine which documents require updating in the index. Depending on the GitHub change log's size, it may take longer for Amazon Kendra to use the change log than to scan all of your documents in GitHub. |
| `GitHubDocumentCrawlProperties` | [GitHubDocumentCrawlProperties](shapes-1.md#githubdocumentcrawlproperties) | no |  | Configuration information to include certain types of GitHub content. You can configure to index repository files only, or also include issues and pull requests, comments, and comment attachments. |
| `RepositoryFilter` | list<string> | no |  | A list of names of the specific repositories you want to index. |
| `InclusionFolderNamePatterns` | list<string> | no |  | A list of regular expression patterns to include certain folder names in your GitHub repository or repositories. Folder names that match the patterns are included in the index. Folder names that don't match the patterns are excluded from the index. If a folder matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the folder isn't included in the index. |
| `InclusionFileTypePatterns` | list<string> | no |  | A list of regular expression patterns to include certain file types in your GitHub repository or repositories. File types that match the patterns are included in the index. File types that don't match the patterns are excluded from the index. If a file matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the file isn't included in the index. |
| `InclusionFileNamePatterns` | list<string> | no |  | A list of regular expression patterns to include certain file names in your GitHub repository or repositories. File names that match the patterns are included in the index. File names that don't match the patterns are excluded from the index. If a file matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the file isn't included in the index. |
| `ExclusionFolderNamePatterns` | list<string> | no |  | A list of regular expression patterns to exclude certain folder names in your GitHub repository or repositories. Folder names that match the patterns are excluded from the index. Folder names that don't match the patterns are included in the index. If a folder matches both an exclusion and inclusion pattern, the exclusion pattern takes precedence and the folder isn't included in the index. |
| `ExclusionFileTypePatterns` | list<string> | no |  | A list of regular expression patterns to exclude certain file types in your GitHub repository or repositories. File types that match the patterns are excluded from the index. File types that don't match the patterns are included in the index. If a file matches both an exclusion and inclusion pattern, the exclusion pattern takes precedence and the file isn't included in the index. |
| `ExclusionFileNamePatterns` | list<string> | no |  | A list of regular expression patterns to exclude certain file names in your GitHub repository or repositories. File names that match the patterns are excluded from the index. File names that don't match the patterns are included in the index. If a file matches both an exclusion and inclusion pattern, the exclusion pattern takes precedence and the file isn't included in the index. |
| `VpcConfiguration` | [DataSourceVpcConfiguration](shapes-1.md#datasourcevpcconfiguration) | no |  | Configuration information of an Amazon Virtual Private Cloud to connect to your GitHub. For more information, see [Configuring a VPC](https://docs.aws.amazon.com/kendra/latest/dg/vpc-configuration.html). |
| `GitHubRepositoryConfigurationFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map GitHub repository attributes or field names to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to GitHub fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The GitHub data source field names must exist in your GitHub custom metadata. |
| `GitHubCommitConfigurationFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map attributes or field names of GitHub commits to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to GitHub fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The GitHub data source field names must exist in your GitHub custom metadata. |
| `GitHubIssueDocumentConfigurationFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map attributes or field names of GitHub issues to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to GitHub fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The GitHub data source field names must exist in your GitHub custom metadata. |
| `GitHubIssueCommentConfigurationFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map attributes or field names of GitHub issue comments to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to GitHub fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The GitHub data source field names must exist in your GitHub custom metadata. |
| `GitHubIssueAttachmentConfigurationFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map attributes or field names of GitHub issue attachments to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to GitHub fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The GitHub data source field names must exist in your GitHub custom metadata. |
| `GitHubPullRequestCommentConfigurationFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map attributes or field names of GitHub pull request comments to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to GitHub fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The GitHub data source field names must exist in your GitHub custom metadata. |
| `GitHubPullRequestDocumentConfigurationFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map attributes or field names of GitHub pull requests to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to GitHub fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The GitHub data source field names must exist in your GitHub custom metadata. |
| `GitHubPullRequestDocumentAttachmentConfigurationFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map attributes or field names of GitHub pull request attachments to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to GitHub fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The GitHub data source field names must exist in your GitHub custom metadata. |

### GroupMembers

- Kind: structure
- A list of users that belong to a group. This is useful for user context filtering, where search results are filtered based on the user or their group access to documents.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MemberGroups` | list<[MemberGroup](shapes-1.md#membergroup)> | no | length 1..1000 | A list of users that belong to a group. This can also include sub groups. For example, the sub groups "Research", "Engineering", and "Sales and Marketing" all belong to the group "Company A". |
| `MemberUsers` | list<[MemberUser](shapes-1.md#memberuser)> | no | length 1..1000 | A list of users that belong to a group. For example, a list of interns all belong to the "Interns" group. |
| `S3PathforGroupMembers` | [S3Path](shapes-2.md#s3path) | no |  | If you have more than 1000 users and/or sub groups for a single group, you need to provide the path to the S3 file that lists your users and sub groups for a group. Your sub groups can contain more than 1000 users, but the list of sub groups that belong to a group (and/or users) must be no more than 1000.<br>You can download this [example S3 file](https://docs.aws.amazon.com/kendra/latest/dg/samples/group_members.zip) that uses the correct format for listing group members. Note, `dataSourceId` is optional. The value of `type` for a group is always `GROUP` and for a user it is always `USER`. |

### HierarchicalPrincipal

- Kind: structure
- Information to define the hierarchy for which documents users should have access to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrincipalList` | list<[Principal](shapes-2.md#principal)> | yes |  | A list of [principal](https://docs.aws.amazon.com/kendra/latest/dg/API_Principal.html) lists that define the hierarchy for which documents users should have access to. Each hierarchical list specifies which user or group has allow or deny access for each document. |

### IndexStatistics

- Kind: structure
- Provides information about the number of documents and the number of questions and answers in an index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FaqStatistics` | [FaqStatistics](shapes-1.md#faqstatistics) | yes |  | The number of question and answer topics in the index. |
| `TextDocumentStatistics` | [TextDocumentStatistics](shapes-2.md#textdocumentstatistics) | yes |  | The number of text documents indexed. |

### OnPremiseConfiguration

- Kind: structure
- Provides the configuration information to connect to GitHub Enterprise Server (on premises).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostUrl` | string | yes | length 1..2048; pattern `^(https?\|ftp\|file):\/\/([^\s]*)$` | The GitHub host URL or API endpoint URL. For example, https://on-prem-host-url/api/v3/ |
| `OrganizationName` | string | yes | length 1..60; pattern `^[A-Za-z0-9_.-]+$` | The name of the organization of the GitHub Enterprise Server (on-premises) account you want to connect to. You can find your organization name by logging into GitHub desktop and selecting Your organizations under your profile picture dropdown. |
| `SslCertificateS3Path` | [S3Path](shapes-2.md#s3path) | yes |  | The path to the SSL certificate stored in an Amazon S3 bucket. You use this to connect to GitHub if you require a secure SSL connection.<br>You can simply generate a self-signed X509 certificate on any computer using OpenSSL. For an example of using OpenSSL to create an X509 certificate, see [Create and sign an X509 certificate](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/configuring-https-ssl.html). |

### OneDriveConfiguration

- Kind: structure
- Provides the configuration information to connect to OneDrive as your data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TenantDomain` | string | yes | length 1..256; pattern `^([a-zA-Z0-9]+(-[a-zA-Z0-9]+)*\.)+[a-z]{2,}$` | The Azure Active Directory domain of the organization. |
| `SecretArn` | string | yes | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an Secrets Managersecret that contains the user name and password to connect to OneDrive. The user name should be the application ID for the OneDrive application, and the password is the application key for the OneDrive application. |
| `OneDriveUsers` | [OneDriveUsers](shapes-2.md#onedriveusers) | yes |  | A list of user accounts whose documents should be indexed. |
| `InclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to include certain documents in your OneDrive. Documents that match the patterns are included in the index. Documents that don't match the patterns are excluded from the index. If a document matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the document isn't included in the index.<br>The pattern is applied to the file name. |
| `ExclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to exclude certain documents in your OneDrive. Documents that match the patterns are excluded from the index. Documents that don't match the patterns are included in the index. If a document matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the document isn't included in the index.<br>The pattern is applied to the file name. |
| `FieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map OneDrive data source attributes or field names to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to OneDrive fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The OneDrive data source field names must exist in your OneDrive custom metadata. |
| `DisableLocalGroups` | boolean | no | model default `false` | `TRUE` to disable local groups information. |

### OneDriveUsers

- Kind: structure
- User accounts whose documents should be indexed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OneDriveUserList` | list<string> | no | length 1..100 | A list of users whose documents should be indexed. Specify the user names in email format, for example, `username@tenantdomain`. If you need to index the documents of more than 10 users, use the `OneDriveUserS3Path` field to specify the location of a file containing a list of users. |
| `OneDriveUserS3Path` | [S3Path](shapes-2.md#s3path) | no |  | The S3 bucket location of a file containing a list of users whose documents should be indexed. |

### Principal

- Kind: structure
- Provides user and group information for [user context filtering](https://docs.aws.amazon.com/kendra/latest/dg/user-context-filter.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..200; pattern `^\P{C}*$` | The name of the user or group. |
| `Type` | [PrincipalType](shapes-1.md#principaltype) | yes |  | The type of principal. |
| `Access` | [ReadAccessType](shapes-2.md#readaccesstype) | yes |  | Whether to allow or deny document access to the principal. |
| `DataSourceId` | string | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the data source the principal should access documents from. |

### QueryResultItem

- Kind: structure
- A single query result.<br>A query result contains information about a document returned by the query. This includes the original location of the document, a list of attributes assigned to the document, and relevant text from the document that satisfies the query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..73 | The unique identifier for the query result item id (`Id`) and the query result item document id (`DocumentId`) combined. The value of this field changes with every request, even when you have the same documents. |
| `Type` | [QueryResultType](shapes-1.md#queryresulttype) | no |  | The type of document within the response. For example, a response could include a question-answer that's relevant to the query. |
| `Format` | [QueryResultFormat](shapes-1.md#queryresultformat) | no |  | If the `Type` of document within the response is `ANSWER`, then it is either a `TABLE` answer or `TEXT` answer. If it's a table answer, a table excerpt is returned in `TableExcerpt`. If it's a text answer, a text excerpt is returned in `DocumentExcerpt`. |
| `AdditionalAttributes` | list<[AdditionalResultAttribute](shapes-2.md#additionalresultattribute)> | no |  | One or more additional fields/attributes associated with the query result. |
| `DocumentId` | string | no | length 1..2048 | The identifier for the document. |
| `DocumentTitle` | [TextWithHighlights](shapes-2.md#textwithhighlights) | no |  | The title of the document. Contains the text of the title and information for highlighting the relevant terms in the title. |
| `DocumentExcerpt` | [TextWithHighlights](shapes-2.md#textwithhighlights) | no |  | An extract of the text in the document. Contains information about highlighting the relevant terms in the excerpt. |
| `DocumentURI` | string | no | length 1..2048; pattern `^(https?\|ftp\|file):\/\/([^\s]*)$` | The URI of the original location of the document. |
| `DocumentAttributes` | list<[DocumentAttribute](shapes-1.md#documentattribute)> | no |  | An array of document fields/attributes assigned to a document in the search results. For example, the document author (`_author`) or the source URI (`_source_uri`) of the document. |
| `ScoreAttributes` | [ScoreAttributes](shapes-2.md#scoreattributes) | no |  | Indicates the confidence level of Amazon Kendra providing a relevant result for the query. Each result is placed into a bin that indicates the confidence, `VERY_HIGH`, `HIGH`, `MEDIUM` and `LOW`. You can use the score to determine if a response meets the confidence needed for your application.<br>The field is only set to `LOW` when the `Type` field is set to `DOCUMENT` and Amazon Kendra is not confident that the result is relevant to the query. |
| `FeedbackToken` | string | no | length 1..2048; pattern `^\P{C}*.\P{C}*$` | A token that identifies a particular result from a particular query. Use this token to provide click-through feedback for the result. For more information, see [Submitting feedback](https://docs.aws.amazon.com/kendra/latest/dg/submitting-feedback.html). |
| `TableExcerpt` | [TableExcerpt](shapes-2.md#tableexcerpt) | no |  | An excerpt from a table within a document. |
| `CollapsedResultDetail` | [CollapsedResultDetail](shapes-2.md#collapsedresultdetail) | no |  | Provides details about a collapsed group of search results. |

### QuipConfiguration

- Kind: structure
- Provides the configuration information to connect to Quip as your data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domain` | string | yes | length 1..63; pattern `^(?!-)[A-Za-z0-9-].*(?<!-)$` | The Quip site domain. For example, https://quip-company.quipdomain.com/browse. The domain in this example is "quipdomain". |
| `SecretArn` | string | yes | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an Secrets Manager secret that contains the key-value pairs that are required to connect to your Quip. The secret must contain a JSON structure with the following keys:<br>- accessToken—The token created in Quip. For more information, see [Using a Quip data source](https://docs.aws.amazon.com/kendra/latest/dg/data-source-slack.html). |
| `CrawlFileComments` | boolean | no | model default `false` | `TRUE` to index file comments. |
| `CrawlChatRooms` | boolean | no | model default `false` | `TRUE` to index the contents of chat rooms. |
| `CrawlAttachments` | boolean | no | model default `false` | `TRUE` to index attachments. |
| `FolderIds` | list<string> | no |  | The identifiers of the Quip folders you want to index. You can find the folder ID in your browser URL when you access your folder in Quip. For example, https://quip-company.quipdomain.com/zlLuOVNSarTL/folder-name. The folder ID in this example is "zlLuOVNSarTL". |
| `ThreadFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map attributes or field names of Quip threads to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Quip fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Quip field names must exist in your Quip custom metadata. |
| `MessageFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map attributes or field names of Quip messages to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Quip fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Quip field names must exist in your Quip custom metadata. |
| `AttachmentFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map attributes or field names of Quip attachments to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Quip fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Quip field names must exist in your Quip custom metadata. |
| `InclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to include certain files in your Quip file system. Files that match the patterns are included in the index. Files that don't match the patterns are excluded from the index. If a file matches both an inclusion pattern and an exclusion pattern, the exclusion pattern takes precedence, and the file isn't included in the index. |
| `ExclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to exclude certain files in your Quip file system. Files that match the patterns are excluded from the index. Files that don’t match the patterns are included in the index. If a file matches both an inclusion pattern and an exclusion pattern, the exclusion pattern takes precedence, and the file isn't included in the index. |
| `VpcConfiguration` | [DataSourceVpcConfiguration](shapes-1.md#datasourcevpcconfiguration) | no |  | Configuration information for an Amazon Virtual Private Cloud (VPC) to connect to your Quip. For more information, see [Configuring a VPC](https://docs.aws.amazon.com/kendra/latest/dg/vpc-configuration.html). |

### ReadAccessType

- Kind: enum

| Value | Description |
|---|---|
| `ALLOW` |  |
| `DENY` |  |

### Relevance

- Kind: structure
- Provides information for tuning the relevance of a field in a search. When a query includes terms that match the field, the results are given a boost in the response based on these tuning parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Freshness` | boolean | no |  | Indicates that this field determines how "fresh" a document is. For example, if document 1 was created on November 5, and document 2 was created on October 31, document 1 is "fresher" than document 2. Only applies to `DATE` fields. |
| `Importance` | integer | no | range 1..10 | The relative importance of the field in the search. Larger numbers provide more of a boost than smaller numbers. |
| `Duration` | string | no | length 1..10; pattern `^[0-9]+[s]$` | Specifies the time period that the boost applies to. For example, to make the boost apply to documents with the field value within the last month, you would use "2628000s". Once the field value is beyond the specified range, the effect of the boost drops off. The higher the importance, the faster the effect drops off. If you don't specify a value, the default is 3 months. The value of the field is a numeric string followed by the character "s", for example "86400s" for one day, or "604800s" for one week.<br>Only applies to `DATE` fields. |
| `RankOrder` | [Order](shapes-1.md#order) | no |  | Determines how values should be interpreted.<br>When the `RankOrder` field is `ASCENDING`, higher numbers are better. For example, a document with a rating score of 10 is higher ranking than a document with a rating score of 1.<br>When the `RankOrder` field is `DESCENDING`, lower numbers are better. For example, in a task tracking application, a priority 1 task is more important than a priority 5 task.<br>Only applies to `LONG` fields. |
| `ValueImportanceMap` | map<string, integer> | no |  | A list of values that should be given a different boost when they appear in the result list. For example, if you are boosting a field called "department", query terms that match the department field are boosted in the result. However, you can add entries from the department field to boost documents with those values higher.<br>For example, you can add entries to the map with names of departments. If you add "HR",5 and "Legal",3 those departments are given special attention when they appear in the metadata of a document. When those terms appear they are given the specified importance instead of the regular importance for the boost. |

### RelevanceFeedback

- Kind: structure
- Provides feedback on how relevant a document is to a search. Your application uses the `SubmitFeedback` API to provide relevance information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResultId` | string | yes | length 1..73 | The identifier of the search result that the user provided relevance feedback for. |
| `RelevanceValue` | [RelevanceType](shapes-2.md#relevancetype) | yes |  | Whether the document was relevant or not relevant to the search. |

### RelevanceType

- Kind: enum

| Value | Description |
|---|---|
| `RELEVANT` |  |
| `NOT_RELEVANT` |  |

### ResourceAlreadyExistException

- Kind: structure (error, client, HTTP 400)
- The resource you want to use already exists. Please check you have provided the correct resource and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^\P{C}*$` |  |

### ResourceInUseException

- Kind: structure (error, client, HTTP 400)
- The resource you want to use is currently in use. Please check you have provided the correct resource and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^\P{C}*$` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource you want to use doesn’t exist. Please check you have provided the correct resource and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^\P{C}*$` |  |

### ResourceUnavailableException

- Kind: structure (error, client, HTTP 404)
- The resource you want to use isn't available. Please check you have provided the correct resource and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^\P{C}*$` |  |

### RetrieveResultItem

- Kind: structure
- A single retrieved relevant passage result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..73 | The identifier of the relevant passage result. |
| `DocumentId` | string | no | length 1..2048 | The identifier of the document. |
| `DocumentTitle` | string | no |  | The title of the document. |
| `Content` | string | no |  | The contents of the relevant passage. |
| `DocumentURI` | string | no | length 1..2048; pattern `^(https?\|ftp\|file):\/\/([^\s]*)$` | The URI of the original location of the document. |
| `DocumentAttributes` | list<[DocumentAttribute](shapes-1.md#documentattribute)> | no |  | An array of document fields/attributes assigned to a document in the search results. For example, the document author (`_author`) or the source URI (`_source_uri`) of the document. |
| `ScoreAttributes` | [ScoreAttributes](shapes-2.md#scoreattributes) | no |  | The confidence score bucket for a retrieved passage result. The confidence bucket provides a relative ranking that indicates how confident Amazon Kendra is that the response is relevant to the query. |

### S3DataSourceConfiguration

- Kind: structure
- Provides the configuration information to connect to an Amazon S3 bucket.<br>Note:<br>Amazon Kendra now supports an upgraded Amazon S3 connector.<br>You must now use the [TemplateConfiguration](https://docs.aws.amazon.com/kendra/latest/APIReference/API_TemplateConfiguration.html) object instead of the `S3DataSourceConfiguration` object to configure your connector.<br>Connectors configured using the older console and API architecture will continue to function as configured. However, you won't be able to edit or update them. If you want to edit or update your connector configuration, you must create a new connector.<br>We recommended migrating your connector workflow to the upgraded version. Support for connectors configured using the older architecture is scheduled to end by June 2024.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketName` | string | yes | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | The name of the bucket that contains the documents. |
| `InclusionPrefixes` | list<string> | no | length 0..250 | A list of S3 prefixes for the documents that should be included in the index. |
| `InclusionPatterns` | list<string> | no | length 0..250 | A list of glob patterns (patterns that can expand a wildcard pattern into a list of path names that match the given pattern) for certain file names and file types to include in your index. If a document matches both an inclusion and exclusion prefix or pattern, the exclusion prefix takes precendence and the document is not indexed. Examples of glob patterns include:<br>- /myapp/config/\*—All files inside config directory.<br>- \*\*/\*.png—All .png files in all directories.<br>- \*\*/\*.{png, ico, md}—All .png, .ico or .md files in all directories.<br>- /myapp/src/\*\*/\*.ts—All .ts files inside src directory (and all its subdirectories).<br>- \*\*/!(\*.module).ts—All .ts files but not .module.ts<br>- \*.png , \*.jpg—All PNG and JPEG image files in a directory (files with the extensions .png and .jpg).<br>- \*internal\*—All files in a directory that contain 'internal' in the file name, such as 'internal', 'internal_only', 'company_internal'.<br>- \*\*/\*internal\*—All internal-related files in a directory and its subdirectories.<br>For more examples, see [Use of Exclude and Include Filters](https://docs.aws.amazon.com/cli/latest/reference/s3/#use-of-exclude-and-include-filters) in the Amazon Web Services CLI Command Reference. |
| `ExclusionPatterns` | list<string> | no | length 0..250 | A list of glob patterns (patterns that can expand a wildcard pattern into a list of path names that match the given pattern) for certain file names and file types to exclude from your index. If a document matches both an inclusion and exclusion prefix or pattern, the exclusion prefix takes precendence and the document is not indexed. Examples of glob patterns include:<br>- /myapp/config/\*—All files inside config directory.<br>- \*\*/\*.png—All .png files in all directories.<br>- \*\*/\*.{png, ico, md}—All .png, .ico or .md files in all directories.<br>- /myapp/src/\*\*/\*.ts—All .ts files inside src directory (and all its subdirectories).<br>- \*\*/!(\*.module).ts—All .ts files but not .module.ts<br>- \*.png , \*.jpg—All PNG and JPEG image files in a directory (files with the extensions .png and .jpg).<br>- \*internal\*—All files in a directory that contain 'internal' in the file name, such as 'internal', 'internal_only', 'company_internal'.<br>- \*\*/\*internal\*—All internal-related files in a directory and its subdirectories.<br>For more examples, see [Use of Exclude and Include Filters](https://docs.aws.amazon.com/cli/latest/reference/s3/#use-of-exclude-and-include-filters) in the Amazon Web Services CLI Command Reference. |
| `DocumentsMetadataConfiguration` | [DocumentsMetadataConfiguration](shapes-1.md#documentsmetadataconfiguration) | no |  |  |
| `AccessControlListConfiguration` | [AccessControlListConfiguration](shapes-1.md#accesscontrollistconfiguration) | no |  | Provides the path to the S3 bucket that contains the user context filtering files for the data source. For the format of the file, see [Access control for S3 data sources](https://docs.aws.amazon.com/kendra/latest/dg/s3-acl.html). |

### S3Path

- Kind: structure
- Information required to find a specific file in an Amazon S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | The name of the S3 bucket that contains the file. |
| `Key` | string | yes | length 1..1024 | The name of the file. |

### SaaSConfiguration

- Kind: structure
- Provides the configuration information to connect to GitHub Enterprise Cloud (SaaS).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationName` | string | yes | length 1..60; pattern `^[A-Za-z0-9_.-]+$` | The name of the organization of the GitHub Enterprise Cloud (SaaS) account you want to connect to. You can find your organization name by logging into GitHub desktop and selecting Your organizations under your profile picture dropdown. |
| `HostUrl` | string | yes | length 1..2048; pattern `^(https?\|ftp\|file):\/\/([^\s]*)$` | The GitHub host URL or API endpoint URL. For example, https://api.github.com. |

### SalesforceChatterFeedConfiguration

- Kind: structure
- The configuration information for syncing a Salesforce chatter feed. The contents of the object comes from the Salesforce FeedItem table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentDataFieldName` | string | yes | length 1..100; pattern `^[a-zA-Z][a-zA-Z0-9_.]*$` | The name of the column in the Salesforce FeedItem table that contains the content to index. Typically this is the `Body` column. |
| `DocumentTitleFieldName` | string | no | length 1..100; pattern `^[a-zA-Z][a-zA-Z0-9_.]*$` | The name of the column in the Salesforce FeedItem table that contains the title of the document. This is typically the `Title` column. |
| `FieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | Maps fields from a Salesforce chatter feed into Amazon Kendra index fields. |
| `IncludeFilterTypes` | list<[SalesforceChatterFeedIncludeFilterType](shapes-2.md#salesforcechatterfeedincludefiltertype)> | no | length 1..2 | Filters the documents in the feed based on status of the user. When you specify `ACTIVE_USERS` only documents from users who have an active account are indexed. When you specify `STANDARD_USER` only documents for Salesforce standard users are documented. You can specify both. |

### SalesforceChatterFeedIncludeFilterType

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE_USER` |  |
| `STANDARD_USER` |  |

### SalesforceConfiguration

- Kind: structure
- Provides the configuration information to connect to Salesforce as your data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerUrl` | string | yes | length 1..2048; pattern `^(https?\|ftp\|file):\/\/([^\s]*)$` | The instance URL for the Salesforce site that you want to index. |
| `SecretArn` | string | yes | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an Secrets Managersecret that contains the key/value pairs required to connect to your Salesforce instance. The secret must contain a JSON structure with the following keys:<br>- authenticationUrl - The OAUTH endpoint that Amazon Kendra connects to get an OAUTH token.<br>- consumerKey - The application public key generated when you created your Salesforce application.<br>- consumerSecret - The application private key generated when you created your Salesforce application.<br>- password - The password associated with the user logging in to the Salesforce instance.<br>- securityToken - The token associated with the user logging in to the Salesforce instance.<br>- username - The user name of the user logging in to the Salesforce instance. |
| `StandardObjectConfigurations` | list<[SalesforceStandardObjectConfiguration](shapes-2.md#salesforcestandardobjectconfiguration)> | no | length 1..17 | Configuration of the Salesforce standard objects that Amazon Kendra indexes. |
| `KnowledgeArticleConfiguration` | [SalesforceKnowledgeArticleConfiguration](shapes-2.md#salesforceknowledgearticleconfiguration) | no |  | Configuration information for the knowledge article types that Amazon Kendra indexes. Amazon Kendra indexes standard knowledge articles and the standard fields of knowledge articles, or the custom fields of custom knowledge articles, but not both. |
| `ChatterFeedConfiguration` | [SalesforceChatterFeedConfiguration](shapes-2.md#salesforcechatterfeedconfiguration) | no |  | Configuration information for Salesforce chatter feeds. |
| `CrawlAttachments` | boolean | no | model default `false` | Indicates whether Amazon Kendra should index attachments to Salesforce objects. |
| `StandardObjectAttachmentConfiguration` | [SalesforceStandardObjectAttachmentConfiguration](shapes-2.md#salesforcestandardobjectattachmentconfiguration) | no |  | Configuration information for processing attachments to Salesforce standard objects. |
| `IncludeAttachmentFilePatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to include certain documents in your Salesforce. Documents that match the patterns are included in the index. Documents that don't match the patterns are excluded from the index. If a document matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the document isn't included in the index.<br>The pattern is applied to the name of the attached file. |
| `ExcludeAttachmentFilePatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to exclude certain documents in your Salesforce. Documents that match the patterns are excluded from the index. Documents that don't match the patterns are included in the index. If a document matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the document isn't included in the index.<br>The pattern is applied to the name of the attached file. |

### SalesforceCustomKnowledgeArticleTypeConfiguration

- Kind: structure
- Provides the configuration information for indexing Salesforce custom articles.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..100; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the configuration. |
| `DocumentDataFieldName` | string | yes | length 1..100; pattern `^[a-zA-Z][a-zA-Z0-9_.]*$` | The name of the field in the custom knowledge article that contains the document data to index. |
| `DocumentTitleFieldName` | string | no | length 1..100; pattern `^[a-zA-Z][a-zA-Z0-9_.]*$` | The name of the field in the custom knowledge article that contains the document title. |
| `FieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | Maps attributes or field names of the custom knowledge article to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Salesforce fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Salesforce data source field names must exist in your Salesforce custom metadata. |

### SalesforceKnowledgeArticleConfiguration

- Kind: structure
- Provides the configuration information for the knowledge article types that Amazon Kendra indexes. Amazon Kendra indexes standard knowledge articles and the standard fields of knowledge articles, or the custom fields of custom knowledge articles, but not both

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IncludedStates` | list<[SalesforceKnowledgeArticleState](shapes-2.md#salesforceknowledgearticlestate)> | yes | length 1..3 | Specifies the document states that should be included when Amazon Kendra indexes knowledge articles. You must specify at least one state. |
| `StandardKnowledgeArticleTypeConfiguration` | [SalesforceStandardKnowledgeArticleTypeConfiguration](shapes-2.md#salesforcestandardknowledgearticletypeconfiguration) | no |  | Configuration information for standard Salesforce knowledge articles. |
| `CustomKnowledgeArticleTypeConfigurations` | list<[SalesforceCustomKnowledgeArticleTypeConfiguration](shapes-2.md#salesforcecustomknowledgearticletypeconfiguration)> | no | length 1..10 | Configuration information for custom Salesforce knowledge articles. |

### SalesforceKnowledgeArticleState

- Kind: enum

| Value | Description |
|---|---|
| `DRAFT` |  |
| `PUBLISHED` |  |
| `ARCHIVED` |  |

### SalesforceStandardKnowledgeArticleTypeConfiguration

- Kind: structure
- Provides the configuration information for standard Salesforce knowledge articles.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentDataFieldName` | string | yes | length 1..100; pattern `^[a-zA-Z][a-zA-Z0-9_.]*$` | The name of the field that contains the document data to index. |
| `DocumentTitleFieldName` | string | no | length 1..100; pattern `^[a-zA-Z][a-zA-Z0-9_.]*$` | The name of the field that contains the document title. |
| `FieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | Maps attributes or field names of the knowledge article to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Salesforce fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Salesforce data source field names must exist in your Salesforce custom metadata. |

### SalesforceStandardObjectAttachmentConfiguration

- Kind: structure
- Provides the configuration information for processing attachments to Salesforce standard objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentTitleFieldName` | string | no | length 1..100; pattern `^[a-zA-Z][a-zA-Z0-9_.]*$` | The name of the field used for the document title. |
| `FieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | One or more objects that map fields in attachments to Amazon Kendra index fields. |

### SalesforceStandardObjectConfiguration

- Kind: structure
- Provides the configuration information for indexing a single standard object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [SalesforceStandardObjectName](shapes-2.md#salesforcestandardobjectname) | yes |  | The name of the standard object. |
| `DocumentDataFieldName` | string | yes | length 1..100; pattern `^[a-zA-Z][a-zA-Z0-9_.]*$` | The name of the field in the standard object table that contains the document contents. |
| `DocumentTitleFieldName` | string | no | length 1..100; pattern `^[a-zA-Z][a-zA-Z0-9_.]*$` | The name of the field in the standard object table that contains the document title. |
| `FieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | Maps attributes or field names of the standard object to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Salesforce fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Salesforce data source field names must exist in your Salesforce custom metadata. |

### SalesforceStandardObjectName

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT` |  |
| `CAMPAIGN` |  |
| `CASE` |  |
| `CONTACT` |  |
| `CONTRACT` |  |
| `DOCUMENT` |  |
| `GROUP` |  |
| `IDEA` |  |
| `LEAD` |  |
| `OPPORTUNITY` |  |
| `PARTNER` |  |
| `PRICEBOOK` |  |
| `PRODUCT` |  |
| `PROFILE` |  |
| `SOLUTION` |  |
| `TASK` |  |
| `USER` |  |

### ScoreAttributes

- Kind: structure
- Provides a relative ranking that indicates how confident Amazon Kendra is that the response is relevant to the query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScoreConfidence` | [ScoreConfidence](shapes-2.md#scoreconfidence) | no |  | A relative ranking for how relevant the response is to the query. |

### ScoreConfidence

- Kind: enum
- Enumeration for query score confidence.

| Value | Description |
|---|---|
| `VERY_HIGH` |  |
| `HIGH` |  |
| `MEDIUM` |  |
| `LOW` |  |
| `NOT_AVAILABLE` |  |

### Search

- Kind: structure
- Provides information about how a custom index field is used during a search.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Facetable` | boolean | no | model default `false` | Indicates that the field can be used to create search facets, a count of results for each value in the field. The default is `false` . |
| `Searchable` | boolean | no | model default `false` | Determines whether the field is used in the search. If the `Searchable` field is `true`, you can use relevance tuning to manually tune how Amazon Kendra weights the field in the search. The default is `true` for string fields and `false` for number and date fields. |
| `Displayable` | boolean | no | model default `false` | Determines whether the field is returned in the query response. The default is `true`. |
| `Sortable` | boolean | no | model default `false` | Determines whether the field can be used to sort the results of a query. If you specify sorting on a field that does not have `Sortable` set to `true`, Amazon Kendra returns an exception. The default is `false`. |

### SeedUrlConfiguration

- Kind: structure
- Provides the configuration information for the seed or starting point URLs to crawl.<br>When selecting websites to index, you must adhere to the [Amazon Acceptable Use Policy](https://aws.amazon.com/aup/) and all other Amazon terms. Remember that you must only use Amazon Kendra Web Crawler to index your own web pages, or web pages that you have authorization to index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SeedUrls` | list<string> | yes | length 0..100 | The list of seed or starting point URLs of the websites you want to crawl.<br>The list can include a maximum of 100 seed URLs. |
| `WebCrawlerMode` | [WebCrawlerMode](shapes-2.md#webcrawlermode) | no |  | You can choose one of the following modes:<br>- `HOST_ONLY`—crawl only the website host names. For example, if the seed URL is "abc.example.com", then only URLs with host name "abc.example.com" are crawled.<br>- `SUBDOMAINS`—crawl the website host names with subdomains. For example, if the seed URL is "abc.example.com", then "a.abc.example.com" and "b.abc.example.com" are also crawled.<br>- `EVERYTHING`—crawl the website host names with subdomains and other domains that the web pages link to.<br>The default mode is set to `HOST_ONLY`. |

### ServerSideEncryptionConfiguration

- Kind: structure
- Provides the identifier of the KMS key used to encrypt data indexed by Amazon Kendra. Amazon Kendra doesn't support asymmetric keys.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KmsKeyId` | string | no | length 1..2048; sensitive | The identifier of the KMS key. Amazon Kendra doesn't support asymmetric keys. |

### ServiceNowAuthenticationType

- Kind: enum

| Value | Description |
|---|---|
| `HTTP_BASIC` |  |
| `OAUTH2` |  |

### ServiceNowBuildVersionType

- Kind: enum

| Value | Description |
|---|---|
| `LONDON` |  |
| `OTHERS` |  |

### ServiceNowConfiguration

- Kind: structure
- Provides the configuration information to connect to ServiceNow as your data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostUrl` | string | yes | length 1..2048; pattern `^(?!(^(https?\|ftp\|file):\/\/))[a-z0-9-]+(\.service-now\.com)$` | The ServiceNow instance that the data source connects to. The host endpoint should look like the following: {instance}.service-now.com. |
| `SecretArn` | string | yes | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of the Secrets Manager secret that contains the user name and password required to connect to the ServiceNow instance. You can also provide OAuth authentication credentials of user name, password, client ID, and client secret. For more information, see [Using a ServiceNow data source](https://docs.aws.amazon.com/kendra/latest/dg/data-source-servicenow.html). |
| `ServiceNowBuildVersion` | [ServiceNowBuildVersionType](shapes-2.md#servicenowbuildversiontype) | yes |  | The identifier of the release that the ServiceNow host is running. If the host is not running the `LONDON` release, use `OTHERS`. |
| `KnowledgeArticleConfiguration` | [ServiceNowKnowledgeArticleConfiguration](shapes-2.md#servicenowknowledgearticleconfiguration) | no |  | Configuration information for crawling knowledge articles in the ServiceNow site. |
| `ServiceCatalogConfiguration` | [ServiceNowServiceCatalogConfiguration](shapes-2.md#servicenowservicecatalogconfiguration) | no |  | Configuration information for crawling service catalogs in the ServiceNow site. |
| `AuthenticationType` | [ServiceNowAuthenticationType](shapes-2.md#servicenowauthenticationtype) | no |  | The type of authentication used to connect to the ServiceNow instance. If you choose `HTTP_BASIC`, Amazon Kendra is authenticated using the user name and password provided in the Secrets Manager secret in the `SecretArn` field. If you choose `OAUTH2`, Amazon Kendra is authenticated using the credentials of client ID, client secret, user name and password.<br>When you use `OAUTH2` authentication, you must generate a token and a client secret using the ServiceNow console. For more information, see [Using a ServiceNow data source](https://docs.aws.amazon.com/kendra/latest/dg/data-source-servicenow.html). |

### ServiceNowKnowledgeArticleConfiguration

- Kind: structure
- Provides the configuration information for crawling knowledge articles in the ServiceNow site.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CrawlAttachments` | boolean | no | model default `false` | `TRUE` to index attachments to knowledge articles. |
| `IncludeAttachmentFilePatterns` | list<string> | no | length 0..250 | A list of regular expression patterns applied to include knowledge article attachments. Attachments that match the patterns are included in the index. Items that don't match the patterns are excluded from the index. If an item matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the item isn't included in the index. |
| `ExcludeAttachmentFilePatterns` | list<string> | no | length 0..250 | A list of regular expression patterns applied to exclude certain knowledge article attachments. Attachments that match the patterns are excluded from the index. Items that don't match the patterns are included in the index. If an item matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the item isn't included in the index. |
| `DocumentDataFieldName` | string | yes | length 1..100; pattern `^[a-zA-Z][a-zA-Z0-9_.]*$` | The name of the ServiceNow field that is mapped to the index document contents field in the Amazon Kendra index. |
| `DocumentTitleFieldName` | string | no | length 1..100; pattern `^[a-zA-Z][a-zA-Z0-9_.]*$` | The name of the ServiceNow field that is mapped to the index document title field. |
| `FieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | Maps attributes or field names of knoweldge articles to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to ServiceNow fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The ServiceNow data source field names must exist in your ServiceNow custom metadata. |
| `FilterQuery` | string | no | length 1..2048; pattern `^\P{C}*$` | A query that selects the knowledge articles to index. The query can return articles from multiple knowledge bases, and the knowledge bases can be public or private.<br>The query string must be one generated by the ServiceNow console. For more information, see [Specifying documents to index with a query](https://docs.aws.amazon.com/kendra/latest/dg/servicenow-query.html). |

### ServiceNowServiceCatalogConfiguration

- Kind: structure
- Provides the configuration information for crawling service catalog items in the ServiceNow site

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CrawlAttachments` | boolean | no | model default `false` | `TRUE` to index attachments to service catalog items. |
| `IncludeAttachmentFilePatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to include certain attachments of catalogs in your ServiceNow. Item that match the patterns are included in the index. Items that don't match the patterns are excluded from the index. If an item matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the item isn't included in the index.<br>The regex is applied to the file name of the attachment. |
| `ExcludeAttachmentFilePatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to exclude certain attachments of catalogs in your ServiceNow. Item that match the patterns are excluded from the index. Items that don't match the patterns are included in the index. If an item matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the item isn't included in the index.<br>The regex is applied to the file name of the attachment. |
| `DocumentDataFieldName` | string | yes | length 1..100; pattern `^[a-zA-Z][a-zA-Z0-9_.]*$` | The name of the ServiceNow field that is mapped to the index document contents field in the Amazon Kendra index. |
| `DocumentTitleFieldName` | string | no | length 1..100; pattern `^[a-zA-Z][a-zA-Z0-9_.]*$` | The name of the ServiceNow field that is mapped to the index document title field. |
| `FieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | Maps attributes or field names of catalogs to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to ServiceNow fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The ServiceNow data source field names must exist in your ServiceNow custom metadata. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- You have exceeded the set limits for your Amazon Kendra service. Please see [Quotas](https://docs.aws.amazon.com/kendra/latest/dg/quotas.html) for more information, or contact [Support](http://aws.amazon.com/contact-us/) to inquire about an increase of limits.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^\P{C}*$` |  |

### SharePointConfiguration

- Kind: structure
- Provides the configuration information to connect to Microsoft SharePoint as your data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SharePointVersion` | [SharePointVersion](shapes-2.md#sharepointversion) | yes |  | The version of Microsoft SharePoint that you use. |
| `Urls` | list<string> | yes | length 1..100 | The Microsoft SharePoint site URLs for the documents you want to index. |
| `SecretArn` | string | yes | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an Secrets Manager secret that contains the user name and password required to connect to the SharePoint instance. For more information, see [Microsoft SharePoint](https://docs.aws.amazon.com/kendra/latest/dg/data-source-sharepoint.html). |
| `CrawlAttachments` | boolean | no | model default `false` | `TRUE` to index document attachments. |
| `UseChangeLog` | boolean | no | model default `false` | `TRUE` to use the SharePoint change log to determine which documents require updating in the index. Depending on the change log's size, it may take longer for Amazon Kendra to use the change log than to scan all of your documents in SharePoint. |
| `InclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to include certain documents in your SharePoint. Documents that match the patterns are included in the index. Documents that don't match the patterns are excluded from the index. If a document matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the document isn't included in the index.<br>The regex applies to the display URL of the SharePoint document. |
| `ExclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to exclude certain documents in your SharePoint. Documents that match the patterns are excluded from the index. Documents that don't match the patterns are included in the index. If a document matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the document isn't included in the index.<br>The regex applies to the display URL of the SharePoint document. |
| `VpcConfiguration` | [DataSourceVpcConfiguration](shapes-1.md#datasourcevpcconfiguration) | no |  | Configuration information for an Amazon Virtual Private Cloud to connect to your Microsoft SharePoint. For more information, see [Configuring a VPC](https://docs.aws.amazon.com/kendra/latest/dg/vpc-configuration.html). |
| `FieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map SharePoint data source attributes or field names to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to SharePoint fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The SharePoint data source field names must exist in your SharePoint custom metadata. |
| `DocumentTitleFieldName` | string | no | length 1..100; pattern `^[a-zA-Z][a-zA-Z0-9_.]*$` | The Microsoft SharePoint attribute field that contains the title of the document. |
| `DisableLocalGroups` | boolean | no | model default `false` | `TRUE` to disable local groups information. |
| `SslCertificateS3Path` | [S3Path](shapes-2.md#s3path) | no |  | The path to the SSL certificate stored in an Amazon S3 bucket. You use this to connect to SharePoint Server if you require a secure SSL connection.<br>You can generate a self-signed X509 certificate on any computer using OpenSSL. For an example of using OpenSSL to create an X509 certificate, see [Create and sign an X509 certificate](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/configuring-https-ssl.html). |
| `AuthenticationType` | [SharePointOnlineAuthenticationType](shapes-2.md#sharepointonlineauthenticationtype) | no |  | Whether you want to connect to SharePoint Online using basic authentication of user name and password, or OAuth authentication of user name, password, client ID, and client secret, or AD App-only authentication of client secret. |
| `ProxyConfiguration` | [ProxyConfiguration](shapes-1.md#proxyconfiguration) | no |  | Configuration information to connect to your Microsoft SharePoint site URLs via instance via a web proxy. You can use this option for SharePoint Server.<br>You must provide the website host name and port number. For example, the host name of https://a.example.com/page1.html is "a.example.com" and the port is 443, the standard port for HTTPS.<br>Web proxy credentials are optional and you can use them to connect to a web proxy server that requires basic authentication of user name and password. To store web proxy credentials, you use a secret in Secrets Manager.<br>It is recommended that you follow best security practices when configuring your web proxy. This includes setting up throttling, setting up logging and monitoring, and applying security patches on a regular basis. If you use your web proxy with multiple data sources, sync jobs that occur at the same time could strain the load on your proxy. It is recommended you prepare your proxy beforehand for any security and load requirements. |

### SharePointOnlineAuthenticationType

- Kind: enum

| Value | Description |
|---|---|
| `HTTP_BASIC` |  |
| `OAUTH2` |  |

### SharePointVersion

- Kind: enum

| Value | Description |
|---|---|
| `SHAREPOINT_2013` |  |
| `SHAREPOINT_2016` |  |
| `SHAREPOINT_ONLINE` |  |
| `SHAREPOINT_2019` |  |

### SiteMapsConfiguration

- Kind: structure
- Provides the configuration information for the sitemap URLs to crawl.<br>When selecting websites to index, you must adhere to the [Amazon Acceptable Use Policy](https://aws.amazon.com/aup/) and all other Amazon terms. Remember that you must only use Amazon Kendra Web Crawler to index your own web pages, or web pages that you have authorization to index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SiteMaps` | list<string> | yes | length 0..3 | The list of sitemap URLs of the websites you want to crawl.<br>The list can include a maximum of three sitemap URLs. |

### SlackConfiguration

- Kind: structure
- Provides the configuration information to connect to Slack as your data source.<br>Note:<br>Amazon Kendra now supports an upgraded Slack connector.<br>You must now use the [TemplateConfiguration](https://docs.aws.amazon.com/kendra/latest/APIReference/API_TemplateConfiguration.html) object instead of the `SlackConfiguration` object to configure your connector.<br>Connectors configured using the older console and API architecture will continue to function as configured. However, you won’t be able to edit or update them. If you want to edit or update your connector configuration, you must create a new connector.<br>We recommended migrating your connector workflow to the upgraded version. Support for connectors configured using the older architecture is scheduled to end by June 2024.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TeamId` | string | yes | length 1..64; pattern `^[A-Z0-9]*$` | The identifier of the team in the Slack workspace. For example, T0123456789.<br>You can find your team ID in the URL of the main page of your Slack workspace. When you log in to Slack via a browser, you are directed to the URL of the main page. For example, https://app.slack.com/client/T0123456789/.... |
| `SecretArn` | string | yes | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an Secrets Manager secret that contains the key-value pairs required to connect to your Slack workspace team. The secret must contain a JSON structure with the following keys:<br>- slackToken—The user or bot token created in Slack. For more information on creating a token in Slack, see [Authentication for a Slack data source](https://docs.aws.amazon.com/kendra/latest/dg/data-source-slack.html#slack-authentication). |
| `VpcConfiguration` | [DataSourceVpcConfiguration](shapes-1.md#datasourcevpcconfiguration) | no |  | Configuration information for an Amazon Virtual Private Cloud to connect to your Slack. For more information, see [Configuring a VPC](https://docs.aws.amazon.com/kendra/latest/dg/vpc-configuration.html). |
| `SlackEntityList` | list<[SlackEntity](shapes-2.md#slackentity)> | yes | length 1..4 | Specify whether to index public channels, private channels, group messages, and direct messages. You can specify one or more of these options. |
| `UseChangeLog` | boolean | no | model default `false` | `TRUE` to use the Slack change log to determine which documents require updating in the index. Depending on the Slack change log's size, it may take longer for Amazon Kendra to use the change log than to scan all of your documents in Slack. |
| `CrawlBotMessage` | boolean | no | model default `false` | `TRUE` to index bot messages from your Slack workspace team. |
| `ExcludeArchived` | boolean | no | model default `false` | `TRUE` to exclude archived messages to index from your Slack workspace team. |
| `SinceCrawlDate` | string | yes | length 10..10; pattern `^(20\d{2})-(0?[1-9]\|1[0-2])-(0?[1-9]\|1\d\|2\d\|3[01])$` | The date to start crawling your data from your Slack workspace team. The date must follow this format: `yyyy-mm-dd`. |
| `LookBackPeriod` | integer | no | range 0..168 | The number of hours for change log to look back from when you last synchronized your data. You can look back up to 7 days or 168 hours.<br>Change log updates your index only if new content was added since you last synced your data. Updated or deleted content from before you last synced does not get updated in your index. To capture updated or deleted content before you last synced, set the `LookBackPeriod` to the number of hours you want change log to look back. |
| `PrivateChannelFilter` | list<string> | no |  | The list of private channel names from your Slack workspace team. You use this if you want to index specific private channels, not all private channels. You can also use regular expression patterns to filter private channels. |
| `PublicChannelFilter` | list<string> | no |  | The list of public channel names to index from your Slack workspace team. You use this if you want to index specific public channels, not all public channels. You can also use regular expression patterns to filter public channels. |
| `InclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to include certain attached files in your Slack workspace team. Files that match the patterns are included in the index. Files that don't match the patterns are excluded from the index. If a file matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the file isn't included in the index. |
| `ExclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to exclude certain attached files in your Slack workspace team. Files that match the patterns are excluded from the index. Files that don’t match the patterns are included in the index. If a file matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the file isn't included in the index. |
| `FieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map Slack data source attributes or field names to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Slack fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Slack data source field names must exist in your Slack custom metadata. |

### SlackEntity

- Kind: enum

| Value | Description |
|---|---|
| `PUBLIC_CHANNEL` |  |
| `PRIVATE_CHANNEL` |  |
| `GROUP_MESSAGE` |  |
| `DIRECT_MESSAGE` |  |

### SortOrder

- Kind: enum

| Value | Description |
|---|---|
| `DESC` |  |
| `ASC` |  |

### SortingConfiguration

- Kind: structure
- Specifies the document attribute to use to sort the response to a Amazon Kendra query. You can specify a single attribute for sorting. The attribute must have the `Sortable` flag set to `true`, otherwise Amazon Kendra returns an exception.<br>You can sort attributes of the following types.<br>- Date value<br>- Long value<br>- String value<br>You can't sort attributes of the following type.<br>- String list value

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentAttributeKey` | string | yes | length 1..200; pattern `^[a-zA-Z0-9_][a-zA-Z0-9_-]*$` | The name of the document attribute used to sort the response. You can use any field that has the `Sortable` flag set to true.<br>You can also sort by any of the following built-in attributes:<br>- \_category<br>- \_created_at<br>- \_last_updated_at<br>- \_version<br>- \_view_count |
| `SortOrder` | [SortOrder](shapes-2.md#sortorder) | yes |  | The order that the results should be returned in. In case of ties, the relevance assigned to the result by Amazon Kendra is used as the tie-breaker. |

### SourceDocument

- Kind: structure
- The document ID and its fields/attributes that are used for a query suggestion, if document fields set to use for query suggestions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentId` | string | no | length 1..2048 | The identifier of the document used for a query suggestion. |
| `SuggestionAttributes` | list<string> | no | length 1..100 | The document fields/attributes used for a query suggestion. |
| `AdditionalAttributes` | list<[DocumentAttribute](shapes-1.md#documentattribute)> | no |  | The additional fields/attributes to include in the response. You can use additional fields to provide extra information in the response. Additional fields are not used to based suggestions on. |

### SpellCorrectedQuery

- Kind: structure
- A query with suggested spell corrections.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SuggestedQueryText` | string | no | length 1..1000 | The query with the suggested spell corrections. |
| `Corrections` | list<[Correction](shapes-1.md#correction)> | no |  | The corrected misspelled word or words in a query. |

### SpellCorrectionConfiguration

- Kind: structure
- Provides the configuration information for suggested query spell corrections.<br>Suggested spell corrections are based on words that appear in your indexed documents and how closely a corrected word matches a misspelled word.<br>This feature is designed with certain defaults or limits. For information on the current limits and how to request more support for some limits, see the [Spell Checker documentation](https://docs.aws.amazon.com/kendra/latest/dg/query-spell-check.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IncludeQuerySpellCheckSuggestions` | boolean | yes | model default `false` | `TRUE` to suggest spell corrections for queries. |

### SqlConfiguration

- Kind: structure
- Provides the configuration information to use a SQL database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryIdentifiersEnclosingOption` | [QueryIdentifiersEnclosingOption](shapes-1.md#queryidentifiersenclosingoption) | no |  | Determines whether Amazon Kendra encloses SQL identifiers for tables and column names in double quotes (") when making a database query.<br>By default, Amazon Kendra passes SQL identifiers the way that they are entered into the data source configuration. It does not change the case of identifiers or enclose them in quotes.<br>PostgreSQL internally converts uppercase characters to lower case characters in identifiers unless they are quoted. Choosing this option encloses identifiers in quotes so that PostgreSQL does not convert the character's case.<br>For MySQL databases, you must enable the `ansi_quotes` option when you set this field to `DOUBLE_QUOTES`. |

### Status

- Kind: structure
- Provides information about the status of documents submitted for indexing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentId` | string | no | length 1..2048 | The identifier of the document. |
| `DocumentStatus` | [DocumentStatus](shapes-1.md#documentstatus) | no |  | The current status of a document.<br>If the document was submitted for deletion, the status is `NOT_FOUND` after the document is deleted. |
| `FailureCode` | string | no | length 1..2048 | Indicates the source of the error. |
| `FailureReason` | string | no | length 1..2048 | Provides detailed information about why the document couldn't be indexed. Use this information to correct the error before you resubmit the document for indexing. |

### SuggestableConfig

- Kind: structure
- Provides the configuration information for a document field/attribute that you want to base query suggestions on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | no | length 1..200; pattern `^[a-zA-Z0-9_][a-zA-Z0-9_-]*$` | The name of the document field/attribute. |
| `Suggestable` | boolean | no |  | `TRUE` means the document field/attribute is suggestible, so the contents within the field can be used for query suggestions. |

### Suggestion

- Kind: structure
- A single query suggestion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..73 | The UUID (universally unique identifier) of a single query suggestion. |
| `Value` | [SuggestionValue](shapes-2.md#suggestionvalue) | no |  | The value for the UUID (universally unique identifier) of a single query suggestion.<br>The value is the text string of a suggestion. |
| `SourceDocuments` | list<[SourceDocument](shapes-2.md#sourcedocument)> | no |  | The list of document IDs and their fields/attributes that are used for a single query suggestion, if document fields set to use for query suggestions. |

### SuggestionHighlight

- Kind: structure
- The text highlights for a single query suggestion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BeginOffset` | integer | no |  | The zero-based location in the response string where the highlight starts. |
| `EndOffset` | integer | no |  | The zero-based location in the response string where the highlight ends. |

### SuggestionTextWithHighlights

- Kind: structure
- Provides text and information about where to highlight the query suggestion text.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | no | length 1..2048 | The query suggestion text to display to the user. |
| `Highlights` | list<[SuggestionHighlight](shapes-2.md#suggestionhighlight)> | no |  | The beginning and end of the query suggestion text that should be highlighted. |

### SuggestionType

- Kind: enum

| Value | Description |
|---|---|
| `QUERY` |  |
| `DOCUMENT_ATTRIBUTES` |  |

### SuggestionValue

- Kind: structure
- The `SuggestionTextWithHighlights` structure information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | [SuggestionTextWithHighlights](shapes-2.md#suggestiontextwithhighlights) | no |  | The `SuggestionTextWithHighlights` structure that contains the query suggestion text and highlights. |

### TableCell

- Kind: structure
- Provides information about a table cell in a table excerpt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no | length 1..2048 | The actual value or content within a table cell. A table cell could contain a date value of a year, or a string value of text, for example. |
| `TopAnswer` | boolean | no | model default `false` | `TRUE` if the response of the table cell is the top answer. This is the cell value or content with the highest confidence score or is the most relevant to the query. |
| `Highlighted` | boolean | no | model default `false` | `TRUE` means that the table cell has a high enough confidence and is relevant to the query, so the value or content should be highlighted. |
| `Header` | boolean | no | model default `false` | `TRUE` means that the table cell should be treated as a header. |

### TableExcerpt

- Kind: structure
- An excerpt from a table within a document. The table excerpt displays up to five columns and three rows, depending on how many table cells are relevant to the query and how many columns are available in the original table. The top most relevant cell is displayed in the table excerpt, along with the next most relevant cells.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Rows` | list<[TableRow](shapes-2.md#tablerow)> | no |  | A list of rows in the table excerpt. |
| `TotalNumberOfRows` | integer | no |  | A count of the number of rows in the original table within the document. |

### TableRow

- Kind: structure
- Information about a row in a table excerpt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cells` | list<[TableCell](shapes-2.md#tablecell)> | no |  | A list of table cells in a row. |

### Tag

- Kind: structure
- A key-value pair that identifies or categorizes an index, FAQ, data source, or other resource. TA tag key and value can consist of Unicode letters, digits, white space, and any of the following symbols: \_ . : / = + - @.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The key for the tag. Keys are not case sensitive and must be unique for the index, FAQ, data source, or other resource. |
| `Value` | string | yes | length 0..256 | The value associated with the tag. The value may be an empty string but it can't be null. |

### TemplateConfiguration

- Kind: structure
- Provides a template for the configuration information to connect to your data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Template` | document | no |  | The template schema used for the data source, where templates schemas are supported.<br>See [Data source template schemas](https://docs.aws.amazon.com/kendra/latest/dg/ds-schemas.html). |

### TextDocumentStatistics

- Kind: structure
- Provides information about text documents indexed in an index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexedTextDocumentsCount` | integer | yes | range 0..; model default `0` | The number of text documents indexed. |
| `IndexedTextBytes` | long | yes | range 0..; model default `0` | The total size, in bytes, of the indexed documents. |

### TextWithHighlights

- Kind: structure
- Provides text and information about where to highlight the text.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | no | length 1..2048 | The text to display to the user. |
| `Highlights` | list<[Highlight](shapes-1.md#highlight)> | no |  | The beginning and end of the text that should be highlighted. |

### ThesaurusStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `UPDATING` |  |
| `ACTIVE_BUT_UPDATE_FAILED` |  |
| `FAILED` |  |

### ThesaurusSummary

- Kind: structure
- An array of summary information for a thesaurus or multiple thesauri.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the thesaurus. |
| `Name` | string | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name of the thesaurus. |
| `Status` | [ThesaurusStatus](shapes-2.md#thesaurusstatus) | no |  | The status of the thesaurus. |
| `CreatedAt` | timestamp | no |  | The Unix timestamp when the thesaurus was created. |
| `UpdatedAt` | timestamp | no |  | The Unix timestamp when the thesaurus was last updated. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling. Please reduce the number of requests and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^\P{C}*$` |  |

### TimeRange

- Kind: structure
- Provides a range of time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | no |  | The Unix timestamp for the beginning of the time range. |
| `EndTime` | timestamp | no |  | The Unix timestamp for the end of the time range. |

### Type

- Kind: enum

| Value | Description |
|---|---|
| `SAAS` |  |
| `ON_PREMISE` |  |

### Urls

- Kind: structure
- Provides the configuration information of the URLs to crawl.<br>You can only crawl websites that use the secure communication protocol, Hypertext Transfer Protocol Secure (HTTPS). If you receive an error when crawling a website, it could be that the website is blocked from crawling.<br>When selecting websites to index, you must adhere to the [Amazon Acceptable Use Policy](https://aws.amazon.com/aup/) and all other Amazon terms. Remember that you must only use Amazon Kendra Web Crawler to index your own web pages, or web pages that you have authorization to index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SeedUrlConfiguration` | [SeedUrlConfiguration](shapes-2.md#seedurlconfiguration) | no |  | Configuration of the seed or starting point URLs of the websites you want to crawl.<br>You can choose to crawl only the website host names, or the website host names with subdomains, or the website host names with subdomains and other domains that the web pages link to.<br>You can list up to 100 seed URLs. |
| `SiteMapsConfiguration` | [SiteMapsConfiguration](shapes-2.md#sitemapsconfiguration) | no |  | Configuration of the sitemap URLs of the websites you want to crawl.<br>Only URLs belonging to the same website host names are crawled. You can list up to three sitemap URLs. |

### UserContext

- Kind: structure
- Provides information about the user context for an Amazon Kendra index.<br>User context filtering is a kind of personalized search with the benefit of controlling access to documents. For example, not all teams that search the company portal for information should access top-secret company documents, nor are these documents relevant to all users. Only specific users or groups of teams given access to top-secret documents should see these documents in their search results.<br>You provide one of the following:<br>- User token<br>- User ID, the groups the user belongs to, and any data sources the groups can access.<br>If you provide both, an exception is thrown.<br>Important:<br>If you're using an Amazon Kendra Gen AI Enterprise Edition index, you can use `UserId`, `Groups`, and `DataSourceGroups` to filter content. If you set the `UserId` to a particular user ID, it also includes all public documents.<br>Amazon Kendra Gen AI Enterprise Edition indices don't support token based document filtering. If you're using an Amazon Kendra Gen AI Enterprise Edition index, Amazon Kendra returns a `ValidationException` error if the `Token` field has a non-null value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Token` | string | no | length 1..100000; pattern `^\P{C}*$` | The user context token for filtering search results for a user. It must be a JWT or a JSON token. |
| `UserId` | string | no | length 1..200; pattern `^\P{C}*$` | The identifier of the user you want to filter search results based on their access to documents. |
| `Groups` | list<string> | no | length 1..2048 | The list of groups you want to filter search results based on the groups' access to documents. |
| `DataSourceGroups` | list<[DataSourceGroup](shapes-1.md#datasourcegroup)> | no | length 1..2048 | The list of data source groups you want to filter search results based on groups' access to documents in that data source. |

### UserContextPolicy

- Kind: enum

| Value | Description |
|---|---|
| `ATTRIBUTE_FILTER` |  |
| `USER_TOKEN` |  |

### UserGroupResolutionConfiguration

- Kind: structure
- Provides the configuration information to get users and groups from an IAM Identity Center identity source. This is useful for user context filtering, where search results are filtered based on the user or their group access to documents. You can also use the [PutPrincipalMapping](https://docs.aws.amazon.com/kendra/latest/dg/API_PutPrincipalMapping.html) API to map users to their groups so that you only need to provide the user ID when you issue the query.<br>To set up an IAM Identity Center identity source in the console to use with Amazon Kendra, see [Getting started with an IAM Identity Center identity source](https://docs.aws.amazon.com/kendra/latest/dg/getting-started-aws-sso.html). You must also grant the required permissions to use IAM Identity Center with Amazon Kendra. For more information, see [IAM roles for IAM Identity Center](https://docs.aws.amazon.com/kendra/latest/dg/iam-roles.html#iam-roles-aws-sso).<br>Amazon Kendra currently does not support using `UserGroupResolutionConfiguration` with an Amazon Web Services organization member account for your IAM Identity Center identify source. You must create your index in the management account for the organization in order to use `UserGroupResolutionConfiguration`.<br>Important:<br>If you're using an Amazon Kendra Gen AI Enterprise Edition index, `UserGroupResolutionConfiguration` isn't supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserGroupResolutionMode` | [UserGroupResolutionMode](shapes-2.md#usergroupresolutionmode) | yes |  | The identity store provider (mode) you want to use to get users and groups. IAM Identity Center is currently the only available mode. Your users and groups must exist in an IAM Identity Center identity source in order to use this mode. |

### UserGroupResolutionMode

- Kind: enum

| Value | Description |
|---|---|
| `AWS_SSO` |  |
| `NONE` |  |

### UserIdentityConfiguration

- Kind: structure
- Provides the configuration information for the identifiers of your users.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdentityAttributeName` | string | no | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The IAM Identity Center field name that contains the identifiers of your users, such as their emails. This is used for [user context filtering](https://docs.aws.amazon.com/kendra/latest/dg/user-context-filter.html) and for granting access to your Amazon Kendra experience. You must set up IAM Identity Center with Amazon Kendra. You must include your users and groups in your Access Control List when you ingest documents into your index. For more information, see [Getting started with an IAM Identity Center identity source](https://docs.aws.amazon.com/kendra/latest/dg/getting-started-aws-sso.html). |

### UserTokenConfiguration

- Kind: structure
- Provides the configuration information for a token.<br>Important:<br>If you're using an Amazon Kendra Gen AI Enterprise Edition index and you try to use `UserTokenConfigurations` to configure user context policy, Amazon Kendra returns a `ValidationException` error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JwtTokenTypeConfiguration` | [JwtTokenTypeConfiguration](shapes-1.md#jwttokentypeconfiguration) | no |  | Information about the JWT token type configuration. |
| `JsonTokenTypeConfiguration` | [JsonTokenTypeConfiguration](shapes-1.md#jsontokentypeconfiguration) | no |  | Information about the JSON token type configuration. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints set by the Amazon Kendra service. Please provide the correct input and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^\P{C}*$` |  |

### Warning

- Kind: structure
- The warning code and message that explains a problem with a query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^\P{C}*$` | The message that explains the problem with the query. |
| `Code` | [WarningCode](shapes-2.md#warningcode) | no |  | The code used to show the type of warning for the query. |

### WarningCode

- Kind: enum

| Value | Description |
|---|---|
| `QUERY_LANGUAGE_INVALID_SYNTAX` |  |

### WebCrawlerConfiguration

- Kind: structure
- Provides the configuration information required for Amazon Kendra Web Crawler.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Urls` | [Urls](shapes-2.md#urls) | yes |  | Specifies the seed or starting point URLs of the websites or the sitemap URLs of the websites you want to crawl.<br>You can include website subdomains. You can list up to 100 seed URLs and up to three sitemap URLs.<br>You can only crawl websites that use the secure communication protocol, Hypertext Transfer Protocol Secure (HTTPS). If you receive an error when crawling a website, it could be that the website is blocked from crawling.<br>When selecting websites to index, you must adhere to the [Amazon Acceptable Use Policy](https://aws.amazon.com/aup/) and all other Amazon terms. Remember that you must only use Amazon Kendra Web Crawler to index your own web pages, or web pages that you have authorization to index. |
| `CrawlDepth` | integer | no | range 0..10 | The 'depth' or number of levels from the seed level to crawl. For example, the seed URL page is depth 1 and any hyperlinks on this page that are also crawled are depth 2. |
| `MaxLinksPerPage` | integer | no | range 1..1000 | The maximum number of URLs on a web page to include when crawling a website. This number is per web page.<br>As a website’s web pages are crawled, any URLs the web pages link to are also crawled. URLs on a web page are crawled in order of appearance.<br>The default maximum links per page is 100. |
| `MaxContentSizePerPageInMegaBytes` | float | no | range 1e-06..50 | The maximum size (in MB) of a web page or attachment to crawl.<br>Files larger than this size (in MB) are skipped/not crawled.<br>The default maximum size of a web page or attachment is set to 50 MB. |
| `MaxUrlsPerMinuteCrawlRate` | integer | no | range 1..300 | The maximum number of URLs crawled per website host per minute.<br>A minimum of one URL is required.<br>The default maximum number of URLs crawled per website host per minute is 300. |
| `UrlInclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to include certain URLs to crawl. URLs that match the patterns are included in the index. URLs that don't match the patterns are excluded from the index. If a URL matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the URL file isn't included in the index. |
| `UrlExclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to exclude certain URLs to crawl. URLs that match the patterns are excluded from the index. URLs that don't match the patterns are included in the index. If a URL matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the URL file isn't included in the index. |
| `ProxyConfiguration` | [ProxyConfiguration](shapes-1.md#proxyconfiguration) | no |  | Configuration information required to connect to your internal websites via a web proxy.<br>You must provide the website host name and port number. For example, the host name of https://a.example.com/page1.html is "a.example.com" and the port is 443, the standard port for HTTPS.<br>Web proxy credentials are optional and you can use them to connect to a web proxy server that requires basic authentication. To store web proxy credentials, you use a secret in [Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html). |
| `AuthenticationConfiguration` | [AuthenticationConfiguration](shapes-1.md#authenticationconfiguration) | no |  | Configuration information required to connect to websites using authentication.<br>You can connect to websites using basic authentication of user name and password. You use a secret in [Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html) to store your authentication credentials.<br>You must provide the website host name and port number. For example, the host name of https://a.example.com/page1.html is "a.example.com" and the port is 443, the standard port for HTTPS. |

### WebCrawlerMode

- Kind: enum

| Value | Description |
|---|---|
| `HOST_ONLY` |  |
| `SUBDOMAINS` |  |
| `EVERYTHING` |  |

### WorkDocsConfiguration

- Kind: structure
- Provides the configuration information to connect to WorkDocs as your data source.<br>WorkDocs connector is available in Oregon, North Virginia, Sydney, Singapore and Ireland regions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationId` | string | yes | length 12..12; pattern `^d-[0-9a-fA-F]{10}$` | The identifier of the directory corresponding to your WorkDocs site repository.<br>You can find the organization ID in the [Directory Service](https://console.aws.amazon.com/directoryservicev2/) by going to Active Directory, then Directories. Your WorkDocs site directory has an ID, which is the organization ID. You can also set up a new WorkDocs directory in the Directory Service console and enable a WorkDocs site for the directory in the WorkDocs console. |
| `CrawlComments` | boolean | no | model default `false` | `TRUE` to include comments on documents in your index. Including comments in your index means each comment is a document that can be searched on.<br>The default is set to `FALSE`. |
| `UseChangeLog` | boolean | no | model default `false` | `TRUE` to use the WorkDocs change log to determine which documents require updating in the index. Depending on the change log's size, it may take longer for Amazon Kendra to use the change log than to scan all of your documents in WorkDocs. |
| `InclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to include certain files in your WorkDocs site repository. Files that match the patterns are included in the index. Files that don't match the patterns are excluded from the index. If a file matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the file isn't included in the index. |
| `ExclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to exclude certain files in your WorkDocs site repository. Files that match the patterns are excluded from the index. Files that don’t match the patterns are included in the index. If a file matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the file isn't included in the index. |
| `FieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map WorkDocs data source attributes or field names to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to WorkDocs fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The WorkDocs data source field names must exist in your WorkDocs custom metadata. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kendra/service/2019-02-03/kendra-2019-02-03.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- End of support: the model description of the data type `AlfrescoConfiguration` says "Support for AlfrescoConfiguration ended May 2023. We recommend migrating to or using the Alfresco data source template schema / TemplateConfiguration API.".
- Deprecated: members of the data type `DataSourceConfiguration`: `AlfrescoConfiguration` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Deprecated AlfrescoConfiguration in favor of TemplateConfiguration").
- End of support: the model description of the data type `GitHubConfiguration` says "We recommended migrating your connector workflow to the upgraded version. Support for connectors configured using the older architecture is scheduled to end by June 2024.".
- End of support: the model description of the data type `S3DataSourceConfiguration` says "We recommended migrating your connector workflow to the upgraded version. Support for connectors configured using the older architecture is scheduled to end by June 2024.".
- End of support: the model description of the data type `SlackConfiguration` says "We recommended migrating your connector workflow to the upgraded version. Support for connectors configured using the older architecture is scheduled to end by June 2024.".

## Related

- [README](README.md)
