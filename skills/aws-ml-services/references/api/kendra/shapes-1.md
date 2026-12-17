---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kendra/service/2019-02-03/kendra-2019-02-03.json
---

# AWSKendraFrontendService data types (kendra) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `kendra`. This page covers data types only; the operations themselves are not included in this reference.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kendra/service/2019-02-03/kendra-2019-02-03.json#L1285-L1295 (shape `AdditionalResultAttributeValueType`, lines 1285-1295 of the model file, verbatim):

```json
    "com.amazonaws.kendra#AdditionalResultAttributeValueType": {
      "type": "enum",
      "members": {
        "TEXT_WITH_HIGHLIGHTS_VALUE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "TEXT_WITH_HIGHLIGHTS_VALUE"
          }
        }
      }
    },
```

## Options / Props

### AccessControlConfigurationSummary

- Kind: structure
- Summary information on an access control configuration that you created for your documents in an index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..36; pattern `^[a-zA-Z0-9-]+$` | The identifier of the access control configuration. |

### AccessControlListConfiguration

- Kind: structure
- Access Control List files for the documents in a data source. For the format of the file, see [Access control for S3 data sources](https://docs.aws.amazon.com/kendra/latest/dg/s3-acl.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyPath` | string | no | length 1..1024 | Path to the Amazon S3 bucket that contains the ACL files. |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You don't have sufficient access to perform this action. Please ensure you have the required permission policies and user accounts and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^\P{C}*$` |  |

### AclConfiguration

- Kind: structure
- Provides information about the column that should be used for filtering the query response by groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AllowedGroupsColumnName` | string | yes | length 1..100; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | A list of groups, separated by semi-colons, that filters a query response based on user context. The document is only returned to users that are in one of the groups specified in the `UserContext` field of the `Query` API. |

### AdditionalResultAttributeValueType

- Kind: enum

| Value | Description |
|---|---|
| `TEXT_WITH_HIGHLIGHTS_VALUE` |  |

### AlfrescoEntity

- Kind: enum

| Value | Description |
|---|---|
| `wiki` |  |
| `blog` |  |
| `documentLibrary` |  |

### AttributeFilter

- Kind: structure
- Filters the search results based on document attributes or fields.<br>You can filter results using attributes for your particular documents. The attributes must exist in your index. For example, if your documents include the custom attribute "Department", you can filter documents that belong to the "HR" department. You would use the `EqualsTo` operation to filter results or documents with "Department" equals to "HR".<br>You can use `AndAllFilters` and `OrAllFilters` in combination with each other or with other operations such as `EqualsTo`. For example:<br>`AndAllFilters`<br>- `EqualsTo`: "Department", "HR"<br>- `OrAllFilters`<br>- `ContainsAny`: "Project Name", ["new hires", "new hiring"]<br>This example filters results or documents that belong to the HR department `AND` belong to projects that contain "new hires" `OR` "new hiring" in the project name (must use `ContainAny` with `StringListValue`). This example is filtering with a depth of 2.<br>You cannot filter more than a depth of 2, otherwise you receive a `ValidationException` exception with the message "AttributeFilter cannot have a depth of more than 2." Also, if you use more than 10 attribute filters in a given list for `AndAllFilters` or `OrAllFilters`, you receive a `ValidationException` with the message "AttributeFilter cannot have a length of more than 10".<br>For examples of using `AttributeFilter`, see [Using document attributes to filter search results](https://docs.aws.amazon.com/kendra/latest/dg/filtering.html#search-filtering).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AndAllFilters` | list<[AttributeFilter](shapes-1.md#attributefilter)> | no |  | Performs a logical `AND` operation on all filters that you specify. |
| `OrAllFilters` | list<[AttributeFilter](shapes-1.md#attributefilter)> | no |  | Performs a logical `OR` operation on all filters that you specify. |
| `NotFilter` | [AttributeFilter](shapes-1.md#attributefilter) | no |  | Performs a logical `NOT` operation on all filters that you specify. |
| `EqualsTo` | [DocumentAttribute](shapes-1.md#documentattribute) | no |  | Performs an equals operation on document attributes/fields and their values. |
| `ContainsAll` | [DocumentAttribute](shapes-1.md#documentattribute) | no |  | Returns true when a document contains all of the specified document attributes/fields. This filter is only applicable to [StringListValue](https://docs.aws.amazon.com/kendra/latest/APIReference/API_DocumentAttributeValue.html). |
| `ContainsAny` | [DocumentAttribute](shapes-1.md#documentattribute) | no |  | Returns true when a document contains any of the specified document attributes/fields. This filter is only applicable to [StringListValue](https://docs.aws.amazon.com/kendra/latest/APIReference/API_DocumentAttributeValue.html). |
| `GreaterThan` | [DocumentAttribute](shapes-1.md#documentattribute) | no |  | Performs a greater than operation on document attributes/fields and their values. Use with the [document attribute type](https://docs.aws.amazon.com/kendra/latest/APIReference/API_DocumentAttributeValue.html) `Date` or `Long`. |
| `GreaterThanOrEquals` | [DocumentAttribute](shapes-1.md#documentattribute) | no |  | Performs a greater or equals than operation on document attributes/fields and their values. Use with the [document attribute type](https://docs.aws.amazon.com/kendra/latest/APIReference/API_DocumentAttributeValue.html) `Date` or `Long`. |
| `LessThan` | [DocumentAttribute](shapes-1.md#documentattribute) | no |  | Performs a less than operation on document attributes/fields and their values. Use with the [document attribute type](https://docs.aws.amazon.com/kendra/latest/APIReference/API_DocumentAttributeValue.html) `Date` or `Long`. |
| `LessThanOrEquals` | [DocumentAttribute](shapes-1.md#documentattribute) | no |  | Performs a less than or equals operation on document attributes/fields and their values. Use with the [document attribute type](https://docs.aws.amazon.com/kendra/latest/APIReference/API_DocumentAttributeValue.html) `Date` or `Long`. |

### AttributeSuggestionsMode

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |

### AuthenticationConfiguration

- Kind: structure
- Provides the configuration information to connect to websites that require user authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BasicAuthentication` | list<[BasicAuthenticationConfiguration](shapes-1.md#basicauthenticationconfiguration)> | no | length 0..10 | The list of configuration information that's required to connect to and crawl a website host using basic authentication credentials.<br>The list includes the name and port number of the website host. |

### BasicAuthenticationConfiguration

- Kind: structure
- Provides the configuration information to connect to websites that require basic user authentication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Host` | string | yes | length 1..253; pattern `^([^\s]*)$` | The name of the website host you want to connect to using authentication credentials.<br>For example, the host name of https://a.example.com/page1.html is "a.example.com". |
| `Port` | integer | yes | range 1..65535 | The port number of the website host you want to connect to using authentication credentials.<br>For example, the port for https://a.example.com/page1.html is 443, the standard port for HTTPS. |
| `Credentials` | string | yes | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an Secrets Manager secret. You create a secret to store your credentials in [Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html)<br>You use a secret if basic authentication credentials are required to connect to a website. The secret stores your credentials of user name and password. |

### BatchDeleteDocumentResponseFailedDocument

- Kind: structure
- Provides information about documents that could not be removed from an index by the `BatchDeleteDocument` API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..2048 | The identifier of the document that couldn't be removed from the index. |
| `DataSourceId` | string | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the data source connector that the document belongs to. |
| `ErrorCode` | [ErrorCode](shapes-1.md#errorcode) | no |  | The error code for why the document couldn't be removed from the index. |
| `ErrorMessage` | string | no | length 1..2048; pattern `^\P{C}*$` | An explanation for why the document couldn't be removed from the index. |

### BatchDeleteFeaturedResultsSetError

- Kind: structure
- Provides information about a set of featured results that couldn't be removed from an index by the [BatchDeleteFeaturedResultsSet](https://docs.aws.amazon.com/kendra/latest/dg/API_BatchDeleteFeaturedResultsSet.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 36..36; pattern `^[a-zA-Z-0-9]*$` | The identifier of the set of featured results that couldn't be removed from the index. |
| `ErrorCode` | [ErrorCode](shapes-1.md#errorcode) | yes |  | The error code for why the set of featured results couldn't be removed from the index. |
| `ErrorMessage` | string | yes | length 1..2048; pattern `^\P{C}*$` | An explanation for why the set of featured results couldn't be removed from the index. |

### BatchGetDocumentStatusResponseError

- Kind: structure
- Provides a response when the status of a document could not be retrieved.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentId` | string | no | length 1..2048 | The identifier of the document whose status could not be retrieved. |
| `DataSourceId` | string | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the data source connector that the failed document belongs to. |
| `ErrorCode` | [ErrorCode](shapes-1.md#errorcode) | no |  | Indicates the source of the error. |
| `ErrorMessage` | string | no | length 1..2048; pattern `^\P{C}*$` | States that the API could not get the status of a document. This could be because the request is not valid or there is a system error. |

### BatchPutDocumentResponseFailedDocument

- Kind: structure
- Provides information about a document that could not be indexed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..2048 | The identifier of the document. |
| `DataSourceId` | string | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the data source connector that the failed document belongs to. |
| `ErrorCode` | [ErrorCode](shapes-1.md#errorcode) | no |  | The type of error that caused the document to fail to be indexed. |
| `ErrorMessage` | string | no | length 1..2048; pattern `^\P{C}*$` | A description of the reason why the document could not be indexed. |

### BoxConfiguration

- Kind: structure
- Provides the configuration information to connect to Box as your data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnterpriseId` | string | yes | length 1..64; pattern `^[A-Z0-9]*$` | The identifier of the Box Enterprise platform. You can find the enterprise ID in the Box Developer Console settings or when you create an app in Box and download your authentication credentials. For example, 801234567. |
| `SecretArn` | string | yes | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an Secrets Manager secret that contains the key-value pairs required to connect to your Box platform. The secret must contain a JSON structure with the following keys:<br>- clientID—The identifier of the client OAuth 2.0 authentication application created in Box.<br>- clientSecret—A set of characters known only to the OAuth 2.0 authentication application created in Box.<br>- publicKeyId—The identifier of the public key contained within an identity certificate.<br>- privateKey—A set of characters that make up an encryption key.<br>- passphrase—A set of characters that act like a password.<br>You create an application in Box to generate the keys or credentials required for the secret. For more information, see [Using a Box data source](https://docs.aws.amazon.com/kendra/latest/dg/data-source-box.html). |
| `UseChangeLog` | boolean | no | model default `false` | `TRUE` to use the Slack change log to determine which documents require updating in the index. Depending on the data source change log's size, it may take longer for Amazon Kendra to use the change log than to scan all of your documents. |
| `CrawlComments` | boolean | no | model default `false` | `TRUE` to index comments. |
| `CrawlTasks` | boolean | no | model default `false` | `TRUE` to index the contents of tasks. |
| `CrawlWebLinks` | boolean | no | model default `false` | `TRUE` to index web links. |
| `FileFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map attributes or field names of Box files to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Box fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Box field names must exist in your Box custom metadata. |
| `TaskFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map attributes or field names of Box tasks to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Box fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Box field names must exist in your Box custom metadata. |
| `CommentFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map attributes or field names of Box comments to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Box fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Box field names must exist in your Box custom metadata. |
| `WebLinkFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map attributes or field names of Box web links to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Box fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Box field names must exist in your Box custom metadata. |
| `InclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to include certain files and folders in your Box platform. Files and folders that match the patterns are included in the index. Files and folders that don't match the patterns are excluded from the index. If a file or folder matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the file or folder isn't included in the index. |
| `ExclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to exclude certain files and folders from your Box platform. Files and folders that match the patterns are excluded from the index.Files and folders that don't match the patterns are included in the index. If a file or folder matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the file or folder isn't included in the index. |
| `VpcConfiguration` | [DataSourceVpcConfiguration](shapes-1.md#datasourcevpcconfiguration) | no |  | Configuration information for an Amazon VPC to connect to your Box. For more information, see [Configuring a VPC](https://docs.aws.amazon.com/kendra/latest/dg/vpc-configuration.html). |

### CapacityUnitsConfiguration

- Kind: structure
- Specifies additional capacity units configured for your Enterprise Edition index. You can add and remove capacity units to fit your usage requirements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StorageCapacityUnits` | integer | yes | range 0.. | The amount of extra storage capacity for an index. A single capacity unit provides 30 GB of storage space or 100,000 documents, whichever is reached first. You can add up to 100 extra capacity units. |
| `QueryCapacityUnits` | integer | yes | range 0.. | The amount of extra query capacity for an index and [GetQuerySuggestions](https://docs.aws.amazon.com/kendra/latest/dg/API_GetQuerySuggestions.html) capacity.<br>A single extra capacity unit for an index provides 0.1 queries per second or approximately 8,000 queries per day. You can add up to 100 extra capacity units.<br>`GetQuerySuggestions` capacity is five times the provisioned query capacity for an index, or the base capacity of 2.5 calls per second, whichever is higher. For example, the base capacity for an index is 0.1 queries per second, and `GetQuerySuggestions` capacity has a base of 2.5 calls per second. If you add another 0.1 queries per second to total 0.2 queries per second for an index, the `GetQuerySuggestions` capacity is 2.5 calls per second (higher than five times 0.2 queries per second). |

### ClickFeedback

- Kind: structure
- Gathers information about when a particular result was clicked by a user. Your application uses the `SubmitFeedback` API to provide click information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResultId` | string | yes | length 1..73 | The identifier of the search result that was clicked. |
| `ClickTime` | timestamp | yes |  | The Unix timestamp when the result was clicked. |

### ColumnConfiguration

- Kind: structure
- Provides information about how Amazon Kendra should use the columns of a database in an index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentIdColumnName` | string | yes | length 1..100; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The column that provides the document's identifier. |
| `DocumentDataColumnName` | string | yes | length 1..100; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The column that contains the contents of the document. |
| `DocumentTitleColumnName` | string | no | length 1..100; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The column that contains the title of the document. |
| `FieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | An array of objects that map database column names to the corresponding fields in an index. You must first create the fields in the index using the `UpdateIndex` API. |
| `ChangeDetectingColumns` | list<string> | yes | length 1..5 | One to five columns that indicate when a document in the database has changed. |

### ConditionOperator

- Kind: enum

| Value | Description |
|---|---|
| `GreaterThan` |  |
| `GreaterThanOrEquals` |  |
| `LessThan` |  |
| `LessThanOrEquals` |  |
| `Equals` |  |
| `NotEquals` |  |
| `Contains` |  |
| `NotContains` |  |
| `Exists` |  |
| `NotExists` |  |
| `BeginsWith` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- A conflict occurred with the request. Please fix any inconsistences with your resources and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^\P{C}*$` |  |

### ConflictingItem

- Kind: structure
- Information about a conflicting query used across different sets of featured results. When you create a featured results set, you must check that the queries are unique per featured results set for each index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryText` | string | no |  | The text of the conflicting query. |
| `SetName` | string | no | length 1..2048 | The name for the set of featured results that the conflicting query belongs to. |
| `SetId` | string | no | length 1..2048 | The identifier of the set of featured results that the conflicting query belongs to. |

### ConfluenceAttachmentConfiguration

- Kind: structure
- Configuration of attachment settings for the Confluence data source. Attachment settings are optional, if you don't specify settings attachments, Amazon Kendra won't index them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CrawlAttachments` | boolean | no | model default `false` | `TRUE` to index attachments of pages and blogs in Confluence. |
| `AttachmentFieldMappings` | list<[ConfluenceAttachmentToIndexFieldMapping](shapes-1.md#confluenceattachmenttoindexfieldmapping)> | no | length 1..11 | Maps attributes or field names of Confluence attachments to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Confluence fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Confluence data source field names must exist in your Confluence custom metadata.<br>If you specify the `AttachentFieldMappings` parameter, you must specify at least one field mapping. |

### ConfluenceAttachmentFieldName

- Kind: enum

| Value | Description |
|---|---|
| `AUTHOR` |  |
| `CONTENT_TYPE` |  |
| `CREATED_DATE` |  |
| `DISPLAY_URL` |  |
| `FILE_SIZE` |  |
| `ITEM_TYPE` |  |
| `PARENT_ID` |  |
| `SPACE_KEY` |  |
| `SPACE_NAME` |  |
| `URL` |  |
| `VERSION` |  |

### ConfluenceAttachmentToIndexFieldMapping

- Kind: structure
- Maps attributes or field names of Confluence attachments to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Confluence fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Confuence data source field names must exist in your Confluence custom metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceFieldName` | [ConfluenceAttachmentFieldName](shapes-1.md#confluenceattachmentfieldname) | no |  | The name of the field in the data source.<br>You must first create the index field using the `UpdateIndex` API. |
| `DateFieldFormat` | string | no | length 4..40; pattern `^(?!\s).*(?<!\s)$` | The format for date fields in the data source. If the field specified in `DataSourceFieldName` is a date field you must specify the date format. If the field is not a date field, an exception is thrown. |
| `IndexFieldName` | string | no | length 1..30; pattern `^\P{C}*$` | The name of the index field to map to the Confluence data source field. The index field type must match the Confluence field type. |

### ConfluenceAuthenticationType

- Kind: enum

| Value | Description |
|---|---|
| `HTTP_BASIC` |  |
| `PAT` |  |

### ConfluenceBlogConfiguration

- Kind: structure
- Configuration of blog settings for the Confluence data source. Blogs are always indexed unless filtered from the index by the `ExclusionPatterns` or `InclusionPatterns` fields in the `ConfluenceConfiguration` object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BlogFieldMappings` | list<[ConfluenceBlogToIndexFieldMapping](shapes-1.md#confluenceblogtoindexfieldmapping)> | no | length 1..9 | Maps attributes or field names of Confluence blogs to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Confluence fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Confluence data source field names must exist in your Confluence custom metadata.<br>If you specify the `BlogFieldMappings` parameter, you must specify at least one field mapping. |

### ConfluenceBlogFieldName

- Kind: enum

| Value | Description |
|---|---|
| `AUTHOR` |  |
| `DISPLAY_URL` |  |
| `ITEM_TYPE` |  |
| `LABELS` |  |
| `PUBLISH_DATE` |  |
| `SPACE_KEY` |  |
| `SPACE_NAME` |  |
| `URL` |  |
| `VERSION` |  |

### ConfluenceBlogToIndexFieldMapping

- Kind: structure
- Maps attributes or field names of Confluence blog to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Confluence fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Confluence data source field names must exist in your Confluence custom metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceFieldName` | [ConfluenceBlogFieldName](shapes-1.md#confluenceblogfieldname) | no |  | The name of the field in the data source. |
| `DateFieldFormat` | string | no | length 4..40; pattern `^(?!\s).*(?<!\s)$` | The format for date fields in the data source. If the field specified in `DataSourceFieldName` is a date field you must specify the date format. If the field is not a date field, an exception is thrown. |
| `IndexFieldName` | string | no | length 1..30; pattern `^\P{C}*$` | The name of the index field to map to the Confluence data source field. The index field type must match the Confluence field type. |

### ConfluenceConfiguration

- Kind: structure
- Provides the configuration information to connect to Confluence as your data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServerUrl` | string | yes | length 1..2048; pattern `^(https?\|ftp\|file):\/\/([^\s]*)$` | The URL of your Confluence instance. Use the full URL of the server. For example, https://server.example.com:port/. You can also use an IP address, for example, https://192.168.1.113/. |
| `SecretArn` | string | yes | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an Secrets Manager secret that contains the user name and password required to connect to the Confluence instance. If you use Confluence Cloud, you use a generated API token as the password.<br>You can also provide authentication credentials in the form of a personal access token. For more information, see [Using a Confluence data source](https://docs.aws.amazon.com/kendra/latest/dg/data-source-confluence.html). |
| `Version` | [ConfluenceVersion](shapes-1.md#confluenceversion) | yes |  | The version or the type of Confluence installation to connect to. |
| `SpaceConfiguration` | [ConfluenceSpaceConfiguration](shapes-1.md#confluencespaceconfiguration) | no |  | Configuration information for indexing Confluence spaces. |
| `PageConfiguration` | [ConfluencePageConfiguration](shapes-1.md#confluencepageconfiguration) | no |  | Configuration information for indexing Confluence pages. |
| `BlogConfiguration` | [ConfluenceBlogConfiguration](shapes-1.md#confluenceblogconfiguration) | no |  | Configuration information for indexing Confluence blogs. |
| `AttachmentConfiguration` | [ConfluenceAttachmentConfiguration](shapes-1.md#confluenceattachmentconfiguration) | no |  | Configuration information for indexing attachments to Confluence blogs and pages. |
| `VpcConfiguration` | [DataSourceVpcConfiguration](shapes-1.md#datasourcevpcconfiguration) | no |  | Configuration information for an Amazon Virtual Private Cloud to connect to your Confluence. For more information, see [Configuring a VPC](https://docs.aws.amazon.com/kendra/latest/dg/vpc-configuration.html). |
| `InclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to include certain blog posts, pages, spaces, or attachments in your Confluence. Content that matches the patterns are included in the index. Content that doesn't match the patterns is excluded from the index. If content matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the content isn't included in the index. |
| `ExclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to exclude certain blog posts, pages, spaces, or attachments in your Confluence. Content that matches the patterns are excluded from the index. Content that doesn't match the patterns is included in the index. If content matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the content isn't included in the index. |
| `ProxyConfiguration` | [ProxyConfiguration](shapes-1.md#proxyconfiguration) | no |  | Configuration information to connect to your Confluence URL instance via a web proxy. You can use this option for Confluence Server.<br>You must provide the website host name and port number. For example, the host name of https://a.example.com/page1.html is "a.example.com" and the port is 443, the standard port for HTTPS.<br>Web proxy credentials are optional and you can use them to connect to a web proxy server that requires basic authentication of user name and password. To store web proxy credentials, you use a secret in Secrets Manager.<br>It is recommended that you follow best security practices when configuring your web proxy. This includes setting up throttling, setting up logging and monitoring, and applying security patches on a regular basis. If you use your web proxy with multiple data sources, sync jobs that occur at the same time could strain the load on your proxy. It is recommended you prepare your proxy beforehand for any security and load requirements. |
| `AuthenticationType` | [ConfluenceAuthenticationType](shapes-1.md#confluenceauthenticationtype) | no |  | Whether you want to connect to Confluence using basic authentication of user name and password, or a personal access token. You can use a personal access token for Confluence Server. |

### ConfluencePageConfiguration

- Kind: structure
- Configuration of the page settings for the Confluence data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PageFieldMappings` | list<[ConfluencePageToIndexFieldMapping](shapes-1.md#confluencepagetoindexfieldmapping)> | no | length 1..12 | Maps attributes or field names of Confluence pages to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Confluence fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Confluence data source field names must exist in your Confluence custom metadata.<br>If you specify the `PageFieldMappings` parameter, you must specify at least one field mapping. |

### ConfluencePageFieldName

- Kind: enum

| Value | Description |
|---|---|
| `AUTHOR` |  |
| `CONTENT_STATUS` |  |
| `CREATED_DATE` |  |
| `DISPLAY_URL` |  |
| `ITEM_TYPE` |  |
| `LABELS` |  |
| `MODIFIED_DATE` |  |
| `PARENT_ID` |  |
| `SPACE_KEY` |  |
| `SPACE_NAME` |  |
| `URL` |  |
| `VERSION` |  |

### ConfluencePageToIndexFieldMapping

- Kind: structure
- Maps attributes or field names of Confluence pages to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Confluence fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Confluence data source field names must exist in your Confluence custom metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceFieldName` | [ConfluencePageFieldName](shapes-1.md#confluencepagefieldname) | no |  | The name of the field in the data source. |
| `DateFieldFormat` | string | no | length 4..40; pattern `^(?!\s).*(?<!\s)$` | The format for date fields in the data source. If the field specified in `DataSourceFieldName` is a date field you must specify the date format. If the field is not a date field, an exception is thrown. |
| `IndexFieldName` | string | no | length 1..30; pattern `^\P{C}*$` | The name of the index field to map to the Confluence data source field. The index field type must match the Confluence field type. |

### ConfluenceSpaceConfiguration

- Kind: structure
- Configuration information for indexing Confluence spaces.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CrawlPersonalSpaces` | boolean | no | model default `false` | `TRUE` to index personal spaces. You can add restrictions to items in personal spaces. If personal spaces are indexed, queries without user context information may return restricted items from a personal space in their results. For more information, see [Filtering on user context](https://docs.aws.amazon.com/kendra/latest/dg/user-context-filter.html). |
| `CrawlArchivedSpaces` | boolean | no | model default `false` | `TRUE` to index archived spaces. |
| `IncludeSpaces` | list<string> | no | length 1.. | A list of space keys for Confluence spaces. If you include a key, the blogs, documents, and attachments in the space are indexed. Spaces that aren't in the list aren't indexed. A space in the list must exist. Otherwise, Amazon Kendra logs an error when the data source is synchronized. If a space is in both the `IncludeSpaces` and the `ExcludeSpaces` list, the space is excluded. |
| `ExcludeSpaces` | list<string> | no | length 1.. | A list of space keys of Confluence spaces. If you include a key, the blogs, documents, and attachments in the space are not indexed. If a space is in both the `ExcludeSpaces` and the `IncludeSpaces` list, the space is excluded. |
| `SpaceFieldMappings` | list<[ConfluenceSpaceToIndexFieldMapping](shapes-1.md#confluencespacetoindexfieldmapping)> | no | length 1..4 | Maps attributes or field names of Confluence spaces to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Confluence fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Confluence data source field names must exist in your Confluence custom metadata.<br>If you specify the `SpaceFieldMappings` parameter, you must specify at least one field mapping. |

### ConfluenceSpaceFieldName

- Kind: enum

| Value | Description |
|---|---|
| `DISPLAY_URL` |  |
| `ITEM_TYPE` |  |
| `SPACE_KEY` |  |
| `URL` |  |

### ConfluenceSpaceToIndexFieldMapping

- Kind: structure
- Maps attributes or field names of Confluence spaces to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Confluence fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Confluence data source field names must exist in your Confluence custom metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceFieldName` | [ConfluenceSpaceFieldName](shapes-1.md#confluencespacefieldname) | no |  | The name of the field in the data source. |
| `DateFieldFormat` | string | no | length 4..40; pattern `^(?!\s).*(?<!\s)$` | The format for date fields in the data source. If the field specified in `DataSourceFieldName` is a date field you must specify the date format. If the field is not a date field, an exception is thrown. |
| `IndexFieldName` | string | no | length 1..30; pattern `^\P{C}*$` | The name of the index field to map to the Confluence data source field. The index field type must match the Confluence field type. |

### ConfluenceVersion

- Kind: enum

| Value | Description |
|---|---|
| `CLOUD` |  |
| `SERVER` |  |

### ConnectionConfiguration

- Kind: structure
- Provides the configuration information that's required to connect to a database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseHost` | string | yes | length 1..253 | The name of the host for the database. Can be either a string (host.subdomain.domain.tld) or an IPv4 or IPv6 address. |
| `DatabasePort` | integer | yes | range 1..65535 | The port that the database uses for connections. |
| `DatabaseName` | string | yes | length 1..100; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the database containing the document data. |
| `TableName` | string | yes | length 1..100; pattern `^[a-zA-Z][a-zA-Z0-9_]*$` | The name of the table that contains the document data. |
| `SecretArn` | string | yes | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an Secrets Manager secret that stores the credentials. The credentials should be a user-password pair. For more information, see [Using a Database Data Source](https://docs.aws.amazon.com/kendra/latest/dg/data-source-database.html). For more information about Secrets Manager, see [What Is Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html) in the Secrets Manager user guide. |

### ContentSourceConfiguration

- Kind: structure
- Provides the configuration information for your content sources, such as data sources, FAQs, and content indexed directly via [BatchPutDocument](https://docs.aws.amazon.com/kendra/latest/dg/API_BatchPutDocument.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceIds` | list<string> | no | length 1..100 | The identifier of the data sources you want to use for your Amazon Kendra experience. |
| `FaqIds` | list<string> | no | length 1..100 | The identifier of the FAQs that you want to use for your Amazon Kendra experience. |
| `DirectPutContent` | boolean | no | model default `false` | `TRUE` to use documents you indexed directly using the `BatchPutDocument` API. |

### ContentType

- Kind: enum

| Value | Description |
|---|---|
| `PDF` |  |
| `HTML` |  |
| `MS_WORD` |  |
| `PLAIN_TEXT` |  |
| `PPT` |  |
| `RTF` |  |
| `XML` |  |
| `XSLT` |  |
| `MS_EXCEL` |  |
| `CSV` |  |
| `JSON` |  |
| `MD` |  |

### Correction

- Kind: structure
- A corrected misspelled word in a query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BeginOffset` | integer | no |  | The zero-based location in the response string or text where the corrected word starts. |
| `EndOffset` | integer | no |  | The zero-based location in the response string or text where the corrected word ends. |
| `Term` | string | no | length 1..2048 | The string or text of a misspelled word in a query. |
| `CorrectedTerm` | string | no | length 1..2048 | The string or text of a corrected misspelled word in a query. |

### CustomDocumentEnrichmentConfiguration

- Kind: structure
- Provides the configuration information for altering document metadata and content during the document ingestion process.<br>For more information, see [Customizing document metadata during the ingestion process](https://docs.aws.amazon.com/kendra/latest/dg/custom-document-enrichment.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InlineConfigurations` | list<[InlineCustomDocumentEnrichmentConfiguration](shapes-1.md#inlinecustomdocumentenrichmentconfiguration)> | no | length 0..100 | Configuration information to alter document attributes or metadata fields and content when ingesting documents into Amazon Kendra. |
| `PreExtractionHookConfiguration` | [HookConfiguration](shapes-1.md#hookconfiguration) | no |  | Configuration information for invoking a Lambda function in Lambda on the original or raw documents before extracting their metadata and text. You can use a Lambda function to apply advanced logic for creating, modifying, or deleting document metadata and content. For more information, see [Advanced data manipulation](https://docs.aws.amazon.com/kendra/latest/dg/custom-document-enrichment.html#advanced-data-manipulation). |
| `PostExtractionHookConfiguration` | [HookConfiguration](shapes-1.md#hookconfiguration) | no |  | Configuration information for invoking a Lambda function in Lambda on the structured documents with their metadata and text extracted. You can use a Lambda function to apply advanced logic for creating, modifying, or deleting document metadata and content. For more information, see [Advanced data manipulation](https://docs.aws.amazon.com/kendra/latest/dg/custom-document-enrichment.html#advanced-data-manipulation). |
| `RoleArn` | string | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an IAM role with permission to run `PreExtractionHookConfiguration` and `PostExtractionHookConfiguration` for altering document metadata and content during the document ingestion process. For more information, see [an IAM roles for Amazon Kendra](https://docs.aws.amazon.com/kendra/latest/dg/iam-roles.html). |

### DataSourceGroup

- Kind: structure
- Data source information for user context filtering.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupId` | string | yes | length 1..200; pattern `^\P{C}*$` | The identifier of the group you want to add to your list of groups. This is for filtering search results based on the groups' access to documents. |
| `DataSourceId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the data source group you want to add to your list of data source groups. This is for filtering search results based on the groups' access to documents in that data source. |

### DataSourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `DELETING` |  |
| `FAILED` |  |
| `UPDATING` |  |
| `ACTIVE` |  |

### DataSourceSummary

- Kind: structure
- Summary information for a Amazon Kendra data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name of the data source. |
| `Id` | string | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier for the data source. |
| `Type` | [DataSourceType](shapes-1.md#datasourcetype) | no |  | The type of the data source. |
| `CreatedAt` | timestamp | no |  | The Unix timestamp when the data source connector was created. |
| `UpdatedAt` | timestamp | no |  | The Unix timestamp when the data source connector was last updated. |
| `Status` | [DataSourceStatus](shapes-1.md#datasourcestatus) | no |  | The status of the data source. When the status is `ACTIVE` the data source is ready to use. |
| `LanguageCode` | string | no | length 2..10; pattern `^[a-zA-Z-]*$` | The code for a language. This shows a supported language for all documents in the data source. English is supported by default. For more information on supported languages, including their codes, see [Adding documents in languages other than English](https://docs.aws.amazon.com/kendra/latest/dg/in-adding-languages.html). |

### DataSourceSyncJob

- Kind: structure
- Provides information about a data source synchronization job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecutionId` | string | no | length 1..2048 | A identifier for the synchronization job. |
| `StartTime` | timestamp | no |  | The Unix timestamp when the synchronization job started. |
| `EndTime` | timestamp | no |  | The Unix timestamp when the synchronization job completed. |
| `Status` | [DataSourceSyncJobStatus](shapes-1.md#datasourcesyncjobstatus) | no |  | The execution status of the synchronization job. When the `Status` field is set to `SUCCEEDED`, the synchronization job is done. If the status code is set to `FAILED`, the `ErrorCode` and `ErrorMessage` fields give you the reason for the failure. |
| `ErrorMessage` | string | no | length 1..2048; pattern `^\P{C}*$` | If the `Status` field is set to `ERROR`, the `ErrorMessage` field contains a description of the error that caused the synchronization to fail. |
| `ErrorCode` | [ErrorCode](shapes-1.md#errorcode) | no |  | If the `Status` field is set to `FAILED`, the `ErrorCode` field indicates the reason the synchronization failed. |
| `DataSourceErrorCode` | string | no | length 1..2048 | If the reason that the synchronization failed is due to an error with the underlying data source, this field contains a code that identifies the error. |
| `Metrics` | [DataSourceSyncJobMetrics](shapes-1.md#datasourcesyncjobmetrics) | no |  | Maps a batch delete document request to a specific data source sync job. This is optional and should only be supplied when documents are deleted by a data source connector. |

### DataSourceSyncJobMetricTarget

- Kind: structure
- Maps a particular data source sync job to a particular data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceId` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The ID of the data source that is running the sync job. |
| `DataSourceSyncJobId` | string | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The ID of the sync job that is running on the data source.<br>If the ID of a sync job is not provided and there is a sync job running, then the ID of this sync job is used and metrics are generated for this sync job.<br>If the ID of a sync job is not provided and there is no sync job running, then no metrics are generated and documents are indexed/deleted at the index level without sync job metrics included. |

### DataSourceSyncJobMetrics

- Kind: structure
- Maps a batch delete document request to a specific data source sync job. This is optional and should only be supplied when documents are deleted by a data source connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentsAdded` | string | no | pattern `^(([1-9][0-9]*)\|0)$` | The number of documents added from the data source up to now in the data source sync. |
| `DocumentsModified` | string | no | pattern `^(([1-9][0-9]*)\|0)$` | The number of documents modified in the data source up to now in the data source sync run. |
| `DocumentsDeleted` | string | no | pattern `^(([1-9][0-9]*)\|0)$` | The number of documents deleted from the data source up to now in the data source sync run. |
| `DocumentsFailed` | string | no | pattern `^(([1-9][0-9]*)\|0)$` | The number of documents that failed to sync from the data source up to now in the data source sync run. |
| `DocumentsScanned` | string | no | pattern `^(([1-9][0-9]*)\|0)$` | The current number of documents crawled by the current sync job in the data source. |

### DataSourceSyncJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |
| `SUCCEEDED` |  |
| `SYNCING` |  |
| `INCOMPLETE` |  |
| `STOPPING` |  |
| `ABORTED` |  |
| `SYNCING_INDEXING` |  |

### DataSourceToIndexFieldMapping

- Kind: structure
- Maps attributes or field names of the documents synced from the data source to Amazon Kendra index field names. You can set up field mappings for each data source when calling [CreateDataSource](https://docs.aws.amazon.com/kendra/latest/APIReference/API_CreateDataSource.html) or [UpdateDataSource](https://docs.aws.amazon.com/kendra/latest/APIReference/API_UpdateDataSource.html) API. To create custom fields, use the `UpdateIndex` API to first create an index field and then map to the data source field. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSourceFieldName` | string | yes | length 1..100; pattern `^[a-zA-Z][a-zA-Z0-9_.]*$` | The name of the field in the data source. You must first create the index field using the `UpdateIndex` API. |
| `DateFieldFormat` | string | no | length 4..40; pattern `^(?!\s).*(?<!\s)$` | The format for date fields in the data source. If the field specified in `DataSourceFieldName` is a date field, you must specify the date format. If the field is not a date field, an exception is thrown. |
| `IndexFieldName` | string | yes | length 1..30; pattern `^\P{C}*$` | The name of the index field to map to the data source field. The index field type must match the data source field type. |

### DataSourceType

- Kind: enum

| Value | Description |
|---|---|
| `S3` |  |
| `SHAREPOINT` |  |
| `DATABASE` |  |
| `SALESFORCE` |  |
| `ONEDRIVE` |  |
| `SERVICENOW` |  |
| `CUSTOM` |  |
| `CONFLUENCE` |  |
| `GOOGLEDRIVE` |  |
| `WEBCRAWLER` |  |
| `WORKDOCS` |  |
| `FSX` |  |
| `SLACK` |  |
| `BOX` |  |
| `QUIP` |  |
| `JIRA` |  |
| `GITHUB` |  |
| `ALFRESCO` |  |
| `TEMPLATE` |  |

### DataSourceVpcConfiguration

- Kind: structure
- Provides the configuration information to connect to an Amazon VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIds` | list<string> | yes | length 1..6 | A list of identifiers for subnets within your Amazon VPC. The subnets should be able to connect to each other in the VPC, and they should have outgoing access to the Internet through a NAT device. |
| `SecurityGroupIds` | list<string> | yes | length 1..10 | A list of identifiers of security groups within your Amazon VPC. The security groups should enable Amazon Kendra to connect to the data source. |

### DatabaseEngineType

- Kind: enum

| Value | Description |
|---|---|
| `RDS_AURORA_MYSQL` |  |
| `RDS_AURORA_POSTGRESQL` |  |
| `RDS_MYSQL` |  |
| `RDS_POSTGRESQL` |  |

### DocumentAttribute

- Kind: structure
- A document attribute or metadata field. To create custom document attributes, see [Custom attributes](https://docs.aws.amazon.com/kendra/latest/dg/custom-attributes.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..200; pattern `^[a-zA-Z0-9_][a-zA-Z0-9_-]*$` | The identifier for the attribute. |
| `Value` | [DocumentAttributeValue](shapes-1.md#documentattributevalue) | yes |  | The value of the attribute. |

### DocumentAttributeCondition

- Kind: structure
- The condition used for the target document attribute or metadata field when ingesting documents into Amazon Kendra. You use this with [DocumentAttributeTarget to apply the condition](https://docs.aws.amazon.com/kendra/latest/dg/API_DocumentAttributeTarget.html).<br>For example, you can create the 'Department' target field and have it prefill department names associated with the documents based on information in the 'Source_URI' field. Set the condition that if the 'Source_URI' field contains 'financial' in its URI value, then prefill the target field 'Department' with the target value 'Finance' for the document.<br>Amazon Kendra cannot create a target field if it has not already been created as an index field. After you create your index field, you can create a document metadata field using `DocumentAttributeTarget`. Amazon Kendra then will map your newly created metadata field to your index field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConditionDocumentAttributeKey` | string | yes | length 1..200; pattern `^[a-zA-Z0-9_][a-zA-Z0-9_-]*$` | The identifier of the document attribute used for the condition.<br>For example, 'Source_URI' could be an identifier for the attribute or metadata field that contains source URIs associated with the documents.<br>Amazon Kendra currently does not support `_document_body` as an attribute key used for the condition. |
| `Operator` | [ConditionOperator](shapes-1.md#conditionoperator) | yes |  | The condition operator.<br>For example, you can use 'Contains' to partially match a string. |
| `ConditionOnValue` | [DocumentAttributeValue](shapes-1.md#documentattributevalue) | no |  | The value used by the operator.<br>For example, you can specify the value 'financial' for strings in the 'Source_URI' field that partially match or contain this value. |

### DocumentAttributeTarget

- Kind: structure
- The target document attribute or metadata field you want to alter when ingesting documents into Amazon Kendra.<br>For example, you can delete customer identification numbers associated with the documents, stored in the document metadata field called 'Customer_ID'. You set the target key as 'Customer_ID' and the deletion flag to `TRUE`. This removes all customer ID values in the field 'Customer_ID'. This would scrub personally identifiable information from each document's metadata.<br>Amazon Kendra cannot create a target field if it has not already been created as an index field. After you create your index field, you can create a document metadata field using `DocumentAttributeTarget`. Amazon Kendra then will map your newly created metadata field to your index field.<br>You can also use this with [DocumentAttributeCondition](https://docs.aws.amazon.com/kendra/latest/dg/API_DocumentAttributeCondition.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetDocumentAttributeKey` | string | no | length 1..200; pattern `^[a-zA-Z0-9_][a-zA-Z0-9_-]*$` | The identifier of the target document attribute or metadata field.<br>For example, 'Department' could be an identifier for the target attribute or metadata field that includes the department names associated with the documents. |
| `TargetDocumentAttributeValueDeletion` | boolean | no | model default `false` | `TRUE` to delete the existing target value for your specified target attribute key. You cannot create a target value and set this to `TRUE`. To create a target value (`TargetDocumentAttributeValue`), set this to `FALSE`. |
| `TargetDocumentAttributeValue` | [DocumentAttributeValue](shapes-1.md#documentattributevalue) | no |  | The target value you want to create for the target attribute.<br>For example, 'Finance' could be the target value for the target attribute key 'Department'. |

### DocumentAttributeValue

- Kind: structure
- The value of a document attribute. You can only provide one value for a document attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StringValue` | string | no | length 1..2048 | A string, such as "department". |
| `StringListValue` | list<string> | no |  | A list of strings. The default maximum length or number of strings is 10. |
| `LongValue` | long | no |  | A long integer value. |
| `DateValue` | timestamp | no |  | A date expressed as an ISO 8601 string.<br>It is important for the time zone to be included in the ISO 8601 date-time format. For example, 2012-03-25T12:30:10+01:00 is the ISO 8601 date-time format for March 25th 2012 at 12:30PM (plus 10 seconds) in Central European Time. |

### DocumentAttributeValueCountPair

- Kind: structure
- Provides the count of documents that match a particular document attribute or field when doing a faceted search.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentAttributeValue` | [DocumentAttributeValue](shapes-1.md#documentattributevalue) | no |  | The value of the attribute/field. For example, "HR". |
| `Count` | integer | no |  | The number of documents in the response that have the attribute/field value for the key. |
| `FacetResults` | list<[FacetResult](shapes-1.md#facetresult)> | no |  | Contains the results of a document attribute/field that is a nested facet. A `FacetResult` contains the counts for each facet nested within a facet.<br>For example, the document attribute or facet "Department" includes a value called "Engineering". In addition, the document attribute or facet "SubDepartment" includes the values "Frontend" and "Backend" for documents assigned to "Engineering". You can display nested facets in the search results so that documents can be searched not only by department but also by a sub department within a department. The counts for documents that belong to "Frontend" and "Backend" within "Engineering" are returned for a query. |

### DocumentAttributeValueType

- Kind: enum

| Value | Description |
|---|---|
| `STRING_VALUE` |  |
| `STRING_LIST_VALUE` |  |
| `LONG_VALUE` |  |
| `DATE_VALUE` |  |

### DocumentInfo

- Kind: structure
- Identifies a document for which to retrieve status information

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentId` | string | yes | length 1..2048 | The identifier of the document. |
| `Attributes` | list<[DocumentAttribute](shapes-1.md#documentattribute)> | no |  | Attributes that identify a specific version of a document to check.<br>The only valid attributes are:<br>- version<br>- datasourceId<br>- jobExecutionId<br>The attributes follow these rules:<br>- `dataSourceId` and `jobExecutionId` must be used together.<br>- `version` is ignored if `dataSourceId` and `jobExecutionId` are not provided.<br>- If `dataSourceId` and `jobExecutionId` are provided, but `version` is not, the version defaults to "0". |

### DocumentStatus

- Kind: enum

| Value | Description |
|---|---|
| `NOT_FOUND` |  |
| `PROCESSING` |  |
| `INDEXED` |  |
| `UPDATED` |  |
| `FAILED` |  |
| `UPDATE_FAILED` |  |

### DocumentsMetadataConfiguration

- Kind: structure
- Document metadata files that contain information such as the document access control information, source URI, document author, and custom attributes. Each metadata file contains metadata about a single document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Prefix` | string | no | length 1..1024 | A prefix used to filter metadata configuration files in the Amazon Web Services S3 bucket. The S3 bucket might contain multiple metadata files. Use `S3Prefix` to include only the desired metadata files. |

### EndpointType

- Kind: enum

| Value | Description |
|---|---|
| `HOME` |  |

### EntityConfiguration

- Kind: structure
- Provides the configuration information for users or groups in your IAM Identity Center identity source to grant access your Amazon Kendra experience.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EntityId` | string | yes | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier of a user or group in your IAM Identity Center identity source. For example, a user ID could be an email. |
| `EntityType` | [EntityType](shapes-1.md#entitytype) | yes |  | Specifies whether you are configuring a `User` or a `Group`. |

### EntityDisplayData

- Kind: structure
- Information about the user entity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserName` | string | no | length 1..100; pattern `^[\S\s]*$`; sensitive | The name of the user. |
| `GroupName` | string | no | length 1..100; pattern `^[\S\s]*$`; sensitive | The name of the group. |
| `IdentifiedUserName` | string | no | length 1..100; pattern `^[\S\s]*$`; sensitive | The user name of the user. |
| `FirstName` | string | no | length 1..100; pattern `^[\S\s]*$`; sensitive | The first name of the user. |
| `LastName` | string | no | length 1..100; pattern `^[\S\s]*$`; sensitive | The last name of the user. |

### EntityPersonaConfiguration

- Kind: structure
- Provides the configuration information for users or groups in your IAM Identity Center identity source for access to your Amazon Kendra experience. Specific permissions are defined for each user or group once they are granted access to your Amazon Kendra experience.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EntityId` | string | yes | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier of a user or group in your IAM Identity Center identity source. For example, a user ID could be an email. |
| `Persona` | [Persona](shapes-1.md#persona) | yes |  | The persona that defines the specific permissions of the user or group in your IAM Identity Center identity source. The available personas or access roles are `Owner` and `Viewer`. For more information on these personas, see [Providing access to your search page](https://docs.aws.amazon.com/kendra/latest/dg/deploying-search-experience-no-code.html#access-search-experience). |

### EntityType

- Kind: enum

| Value | Description |
|---|---|
| `USER` |  |
| `GROUP` |  |

### ErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `InternalError` |  |
| `InvalidRequest` |  |

### ExpandConfiguration

- Kind: structure
- Specifies the configuration information needed to customize how collapsed search result groups expand.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResultItemsToExpand` | integer | no |  | The number of collapsed search result groups to expand. If you set this value to 10, for example, only the first 10 out of 100 result groups will have expand functionality. |
| `MaxExpandedResultsPerItem` | integer | no |  | The number of expanded results to show per collapsed primary document. For instance, if you set this value to 3, then at most 3 results per collapsed group will be displayed. |

### ExperienceEndpoint

- Kind: structure
- Provides the configuration information for the endpoint for your Amazon Kendra experience.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointType` | [EndpointType](shapes-1.md#endpointtype) | no |  | The type of endpoint for your Amazon Kendra experience. The type currently available is `HOME`, which is a unique and fully hosted URL to the home page of your Amazon Kendra experience. |
| `Endpoint` | string | no | length 1..2048; pattern `^\P{C}*$` | The endpoint of your Amazon Kendra experience. |

### ExperienceEntitiesSummary

- Kind: structure
- Summary information for users or groups in your IAM Identity Center identity source with granted access to your Amazon Kendra experience. You can create an Amazon Kendra experience such as a search application. For more information on creating a search application experience, see [Building a search experience with no code](https://docs.aws.amazon.com/kendra/latest/dg/deploying-search-experience-no-code.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EntityId` | string | no | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier of a user or group in your IAM Identity Center identity source. For example, a user ID could be an email. |
| `EntityType` | [EntityType](shapes-1.md#entitytype) | no |  | Shows the type as `User` or `Group`. |
| `DisplayData` | [EntityDisplayData](shapes-1.md#entitydisplaydata) | no |  | Information about the user entity. |

### ExperienceStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `FAILED` |  |

### ExperiencesSummary

- Kind: structure
- Summary information for your Amazon Kendra experience. You can create an Amazon Kendra experience such as a search application. For more information on creating a search application experience, see [Building a search experience with no code](https://docs.aws.amazon.com/kendra/latest/dg/deploying-search-experience-no-code.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name of your Amazon Kendra experience. |
| `Id` | string | no | length 1..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of your Amazon Kendra experience. |
| `CreatedAt` | timestamp | no |  | The Unix timestamp when your Amazon Kendra experience was created. |
| `Status` | [ExperienceStatus](shapes-1.md#experiencestatus) | no |  | The processing status of your Amazon Kendra experience. |
| `Endpoints` | list<[ExperienceEndpoint](shapes-1.md#experienceendpoint)> | no | length 1..2 | The endpoint URLs for your Amazon Kendra experiences. The URLs are unique and fully hosted by Amazon Web Services. |

### Facet

- Kind: structure
- Information about a document attribute or field. You can use document attributes as facets.<br>For example, the document attribute or facet "Department" includes the values "HR", "Engineering", and "Accounting". You can display these values in the search results so that documents can be searched by department.<br>You can display up to 10 facet values per facet for a query. If you want to increase this limit, contact [Support](http://aws.amazon.com/contact-us/).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentAttributeKey` | string | no | length 1..200; pattern `^[a-zA-Z0-9_][a-zA-Z0-9_-]*$` | The unique key for the document attribute. |
| `Facets` | list<[Facet](shapes-1.md#facet)> | no |  | An array of document attributes that are nested facets within a facet.<br>For example, the document attribute or facet "Department" includes a value called "Engineering". In addition, the document attribute or facet "SubDepartment" includes the values "Frontend" and "Backend" for documents assigned to "Engineering". You can display nested facets in the search results so that documents can be searched not only by department but also by a sub department within a department. This helps your users further narrow their search.<br>You can only have one nested facet within a facet. If you want to increase this limit, contact [Support](http://aws.amazon.com/contact-us/). |
| `MaxResults` | integer | no | range 0..5000; model default `0` | Maximum number of facet values per facet. The default is 10. You can use this to limit the number of facet values to less than 10. If you want to increase the default, contact [Support](http://aws.amazon.com/contact-us/). |

### FacetResult

- Kind: structure
- The facet values for the documents in the response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DocumentAttributeKey` | string | no | length 1..200; pattern `^[a-zA-Z0-9_][a-zA-Z0-9_-]*$` | The key for the facet values. This is the same as the `DocumentAttributeKey` provided in the query. |
| `DocumentAttributeValueType` | [DocumentAttributeValueType](shapes-1.md#documentattributevaluetype) | no |  | The data type of the facet value. This is the same as the type defined for the index field when it was created. |
| `DocumentAttributeValueCountPairs` | list<[DocumentAttributeValueCountPair](shapes-1.md#documentattributevaluecountpair)> | no |  | An array of key/value pairs, where the key is the value of the attribute and the count is the number of documents that share the key value. |

### FailedEntity

- Kind: structure
- Information on the users or groups in your IAM Identity Center identity source that failed to properly configure with your Amazon Kendra experience.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EntityId` | string | no | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier of the user or group in your IAM Identity Center identity source. For example, a user ID could be an email. |
| `ErrorMessage` | string | no | length 1..2048; pattern `^\P{C}*$` | The reason the user or group in your IAM Identity Center identity source failed to properly configure with your Amazon Kendra experience. |

### FaqFileFormat

- Kind: enum

| Value | Description |
|---|---|
| `CSV` |  |
| `CSV_WITH_HEADER` |  |
| `JSON` |  |

### FaqStatistics

- Kind: structure
- Provides statistical information about the FAQ questions and answers for an index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexedQuestionAnswersCount` | integer | yes | range 0..; model default `0` | The total number of FAQ questions and answers for an index. |

### FaqStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `UPDATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `FAILED` |  |

### FaqSummary

- Kind: structure
- Summary information for frequently asked questions and answers included in an index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the FAQ. |
| `Name` | string | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name that you assigned the FAQ when you created or updated the FAQ. |
| `Status` | [FaqStatus](shapes-1.md#faqstatus) | no |  | The current status of the FAQ. When the status is `ACTIVE` the FAQ is ready for use. |
| `CreatedAt` | timestamp | no |  | The Unix timestamp when the FAQ was created. |
| `UpdatedAt` | timestamp | no |  | The Unix timestamp when the FAQ was last updated. |
| `FileFormat` | [FaqFileFormat](shapes-1.md#faqfileformat) | no |  | The file type used to create the FAQ. |
| `LanguageCode` | string | no | length 2..10; pattern `^[a-zA-Z-]*$` | The code for a language. This shows a supported language for the FAQ document as part of the summary information for FAQs. English is supported by default. For more information on supported languages, including their codes, see [Adding documents in languages other than English](https://docs.aws.amazon.com/kendra/latest/dg/in-adding-languages.html). |

### FeaturedDocument

- Kind: structure
- A featured document. This document is displayed at the top of the search results page, placed above all other results for certain queries. If there's an exact match of a query, then the document is featured in the search results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..2048 | The identifier of the document to feature in the search results. You can use the [Query](https://docs.aws.amazon.com/kendra/latest/dg/API_Query.html) API to search for specific documents with their document IDs included in the result items, or you can use the console. |

### FeaturedDocumentMissing

- Kind: structure
- A document ID doesn't exist but you have specified as a featured document. Amazon Kendra cannot feature the document if it doesn't exist in the index. You can check the status of a document and its ID or check for documents with status errors using the [BatchGetDocumentStatus](https://docs.aws.amazon.com/kendra/latest/dg/API_BatchGetDocumentStatus.html) API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..2048 | The identifier of the document that doesn't exist but you have specified as a featured document. |

### FeaturedDocumentWithMetadata

- Kind: structure
- A featured document with its metadata information. This document is displayed at the top of the search results page, placed above all other results for certain queries. If there's an exact match of a query, then the document is featured in the search results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..2048 | The identifier of the featured document with its metadata. You can use the [Query](https://docs.aws.amazon.com/kendra/latest/dg/API_Query.html) API to search for specific documents with their document IDs included in the result items, or you can use the console. |
| `Title` | string | no | length 1..2048 | The main title of the featured document. |
| `URI` | string | no | length 1..2048; pattern `^(https?\|ftp\|file):\/\/([^\s]*)$` | The source URI location of the featured document. |

### FeaturedResultsConflictException

- Kind: structure (error, client, HTTP 409)
- An error message with a list of conflicting queries used across different sets of featured results. This occurred with the request for a new featured results set. Check that the queries you specified for featured results are unique per featured results set for each index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048 | An explanation for the conflicting queries. |
| `ConflictingItems` | list<[ConflictingItem](shapes-1.md#conflictingitem)> | no |  | A list of the conflicting queries, including the query text, the name for the featured results set, and the identifier of the featured results set. |

### FeaturedResultsSet

- Kind: structure
- A set of featured results that are displayed at the top of your search results. Featured results are placed above all other results for certain queries. If there's an exact match of a query, then one or more specific documents are featured in the search results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeaturedResultsSetId` | string | no | length 36..36; pattern `^[a-zA-Z-0-9]*$` | The identifier of the set of featured results. |
| `FeaturedResultsSetName` | string | no | length 1..1000; pattern `^[a-zA-Z0-9][ a-zA-Z0-9_-]*$` | The name for the set of featured results. |
| `Description` | string | no | length 0..1000; pattern `^\P{C}*$` | The description for the set of featured results. |
| `Status` | [FeaturedResultsSetStatus](shapes-1.md#featuredresultssetstatus) | no |  | The current status of the set of featured results. When the value is `ACTIVE`, featured results are ready for use. You can still configure your settings before setting the status to `ACTIVE`. You can set the status to `ACTIVE` or `INACTIVE` using the [UpdateFeaturedResultsSet](https://docs.aws.amazon.com/kendra/latest/dg/API_UpdateFeaturedResultsSet.html) API. The queries you specify for featured results must be unique per featured results set for each index, whether the status is `ACTIVE` or `INACTIVE`. |
| `QueryTexts` | list<string> | no | length 0..49 | The list of queries for featuring results.<br>Specific queries are mapped to specific documents for featuring in the results. If a query contains an exact match, then one or more specific documents are featured in the results. The exact match applies to the full query. For example, if you only specify 'Kendra', queries such as 'How does kendra semantically rank results?' will not render the featured results. Featured results are designed for specific queries, rather than queries that are too broad in scope. |
| `FeaturedDocuments` | list<[FeaturedDocument](shapes-1.md#featureddocument)> | no |  | The list of document IDs for the documents you want to feature at the top of the search results page. You can use the [Query](https://docs.aws.amazon.com/kendra/latest/dg/API_Query.html) API to search for specific documents with their document IDs included in the result items, or you can use the console.<br>You can add up to four featured documents. You can request to increase this limit by contacting [Support](http://aws.amazon.com/contact-us/).<br>Specific queries are mapped to specific documents for featuring in the results. If a query contains an exact match, then one or more specific documents are featured in the results. The exact match applies to the full query. For example, if you only specify 'Kendra', queries such as 'How does kendra semantically rank results?' will not render the featured results. Featured results are designed for specific queries, rather than queries that are too broad in scope. |
| `LastUpdatedTimestamp` | long | no |  | The Unix timestamp when the set of featured results was last updated. |
| `CreationTimestamp` | long | no |  | The Unix timestamp when the set of featured results was created. |

### FeaturedResultsSetStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |

### FeaturedResultsSetSummary

- Kind: structure
- Summary information for a set of featured results. Featured results are placed above all other results for certain queries. If there's an exact match of a query, then one or more specific documents are featured in the search results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeaturedResultsSetId` | string | no | length 36..36; pattern `^[a-zA-Z-0-9]*$` | The identifier of the set of featured results. |
| `FeaturedResultsSetName` | string | no | length 1..1000; pattern `^[a-zA-Z0-9][ a-zA-Z0-9_-]*$` | The name for the set of featured results. |
| `Status` | [FeaturedResultsSetStatus](shapes-1.md#featuredresultssetstatus) | no |  | The current status of the set of featured results. When the value is `ACTIVE`, featured results are ready for use. You can still configure your settings before setting the status to `ACTIVE`. You can set the status to `ACTIVE` or `INACTIVE` using the [UpdateFeaturedResultsSet](https://docs.aws.amazon.com/kendra/latest/dg/API_UpdateFeaturedResultsSet.html) API. The queries you specify for featured results must be unique per featured results set for each index, whether the status is `ACTIVE` or `INACTIVE`. |
| `LastUpdatedTimestamp` | long | no |  | The Unix timestamp when the set of featured results was last updated. |
| `CreationTimestamp` | long | no |  | The Unix timestamp when the set of featured results was created. |

### FsxConfiguration

- Kind: structure
- Provides the configuration information to connect to Amazon FSx as your data source.<br>Note:<br>Amazon Kendra now supports an upgraded Amazon FSx Windows connector.<br>You must now use the [TemplateConfiguration](https://docs.aws.amazon.com/kendra/latest/APIReference/API_TemplateConfiguration.html) object instead of the `FsxConfiguration` object to configure your connector.<br>Connectors configured using the older console and API architecture will continue to function as configured. However, you won't be able to edit or update them. If you want to edit or update your connector configuration, you must create a new connector.<br>We recommended migrating your connector workflow to the upgraded version. Support for connectors configured using the older architecture is scheduled to end by June 2024.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileSystemId` | string | yes | length 11..21; pattern `^(fs-[0-9a-f]{8,})$` | The identifier of the Amazon FSx file system.<br>You can find your file system ID on the file system dashboard in the Amazon FSx console. For information on how to create a file system in Amazon FSx console, using Windows File Server as an example, see [Amazon FSx Getting started guide](https://docs.aws.amazon.com/fsx/latest/WindowsGuide/getting-started-step1.html). |
| `FileSystemType` | [FsxFileSystemType](shapes-1.md#fsxfilesystemtype) | yes |  | The Amazon FSx file system type. Windows is currently the only supported type. |
| `VpcConfiguration` | [DataSourceVpcConfiguration](shapes-1.md#datasourcevpcconfiguration) | yes |  | Configuration information for an Amazon Virtual Private Cloud to connect to your Amazon FSx. Your Amazon FSx instance must reside inside your VPC. |
| `SecretArn` | string | no | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an Secrets Manager secret that contains the key-value pairs required to connect to your Amazon FSx file system. Windows is currently the only supported type. The secret must contain a JSON structure with the following keys:<br>- username—The Active Directory user name, along with the Domain Name System (DNS) domain name. For example, user@corp.example.com. The Active Directory user account must have read and mounting access to the Amazon FSx file system for Windows.<br>- password—The password of the Active Directory user account with read and mounting access to the Amazon FSx Windows file system. |
| `InclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to include certain files in your Amazon FSx file system. Files that match the patterns are included in the index. Files that don't match the patterns are excluded from the index. If a file matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the file isn't included in the index. |
| `ExclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to exclude certain files in your Amazon FSx file system. Files that match the patterns are excluded from the index. Files that don't match the patterns are included in the index. If a file matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the file isn't included in the index. |
| `FieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map Amazon FSx data source attributes or field names to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Amazon FSx fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Amazon FSx data source field names must exist in your Amazon FSx custom metadata. |

### FsxFileSystemType

- Kind: enum

| Value | Description |
|---|---|
| `WINDOWS` |  |

### GitHubDocumentCrawlProperties

- Kind: structure
- Provides the configuration information to include certain types of GitHub content. You can configure to index repository files only, or also include issues and pull requests, comments, and comment attachments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CrawlRepositoryDocuments` | boolean | no | model default `false` | `TRUE` to index all files with a repository. |
| `CrawlIssue` | boolean | no | model default `false` | `TRUE` to index all issues within a repository. |
| `CrawlIssueComment` | boolean | no | model default `false` | `TRUE` to index all comments on issues. |
| `CrawlIssueCommentAttachment` | boolean | no | model default `false` | `TRUE` to include all comment attachments for issues. |
| `CrawlPullRequest` | boolean | no | model default `false` | `TRUE` to index all pull requests within a repository. |
| `CrawlPullRequestComment` | boolean | no | model default `false` | `TRUE` to index all comments on pull requests. |
| `CrawlPullRequestCommentAttachment` | boolean | no | model default `false` | `TRUE` to include all comment attachments for pull requests. |

### GoogleDriveConfiguration

- Kind: structure
- Provides the configuration information to connect to Google Drive as your data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretArn` | string | yes | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of a Secrets Managersecret that contains the credentials required to connect to Google Drive. For more information, see [Using a Google Workspace Drive data source](https://docs.aws.amazon.com/kendra/latest/dg/data-source-google-drive.html). |
| `InclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to include certain items in your Google Drive, including shared drives and users' My Drives. Items that match the patterns are included in the index. Items that don't match the patterns are excluded from the index. If an item matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the item isn't included in the index. |
| `ExclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to exclude certain items in your Google Drive, including shared drives and users' My Drives. Items that match the patterns are excluded from the index. Items that don't match the patterns are included in the index. If an item matches both an inclusion and exclusion pattern, the exclusion pattern takes precedence and the item isn't included in the index. |
| `FieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | Maps Google Drive data source attributes or field names to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Google Drive fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Google Drive data source field names must exist in your Google Drive custom metadata. |
| `ExcludeMimeTypes` | list<string> | no | length 0..30 | A list of MIME types to exclude from the index. All documents matching the specified MIME type are excluded.<br>For a list of MIME types, see [Using a Google Workspace Drive data source](https://docs.aws.amazon.com/kendra/latest/dg/data-source-google-drive.html). |
| `ExcludeUserAccounts` | list<string> | no | length 0..100 | A list of email addresses of the users. Documents owned by these users are excluded from the index. Documents shared with excluded users are indexed unless they are excluded in another way. |
| `ExcludeSharedDrives` | list<string> | no | length 0..100 | A list of identifiers or shared drives to exclude from the index. All files and folders stored on the shared drive are excluded. |

### GroupOrderingIdSummary

- Kind: structure
- Summary information on the processing of `PUT` and `DELETE` actions for mapping users to their groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [PrincipalMappingStatus](shapes-1.md#principalmappingstatus) | no |  | The current processing status of actions for mapping users to their groups. The status can be either `PROCESSING`, `SUCCEEDED`, `DELETING`, `DELETED`, or `FAILED`. |
| `LastUpdatedAt` | timestamp | no |  | The Unix timestamp when an action was last updated. An action can be a `PUT` or `DELETE` action for mapping users to their groups. |
| `ReceivedAt` | timestamp | no |  | The Unix timestamp when an action was received by Amazon Kendra. An action can be a `PUT` or `DELETE` action for mapping users to their groups. |
| `OrderingId` | long | no | range 0..32535158400000 | The order in which actions should complete processing. An action can be a `PUT` or `DELETE` action for mapping users to their groups. |
| `FailureReason` | string | no | length 1..2048; pattern `^\P{C}*$` | The reason an action could not be processed. An action can be a `PUT` or `DELETE` action for mapping users to their groups. |

### GroupSummary

- Kind: structure
- Summary information for groups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupId` | string | no | length 1..1024; pattern `^\P{C}*$` | The identifier of the group you want group summary information on. |
| `OrderingId` | long | no | range 0..32535158400000 | The timestamp identifier used for the latest `PUT` or `DELETE` action. |

### Highlight

- Kind: structure
- Provides information that you can use to highlight a search result so that your users can quickly identify terms in the response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BeginOffset` | integer | yes |  | The zero-based location in the response string where the highlight starts. |
| `EndOffset` | integer | yes |  | The zero-based location in the response string where the highlight ends. |
| `TopAnswer` | boolean | no | model default `false` | Indicates whether the response is the best response. True if this is the best response; otherwise, false. |
| `Type` | [HighlightType](shapes-1.md#highlighttype) | no |  | The highlight type. |

### HighlightType

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `THESAURUS_SYNONYM` |  |

### HookConfiguration

- Kind: structure
- Provides the configuration information for invoking a Lambda function in Lambda to alter document metadata and content when ingesting documents into Amazon Kendra. You can configure your Lambda function using [PreExtractionHookConfiguration](https://docs.aws.amazon.com/kendra/latest/dg/API_CustomDocumentEnrichmentConfiguration.html) if you want to apply advanced alterations on the original or raw documents. If you want to apply advanced alterations on the Amazon Kendra structured documents, you must configure your Lambda function using [PostExtractionHookConfiguration](https://docs.aws.amazon.com/kendra/latest/dg/API_CustomDocumentEnrichmentConfiguration.html). You can only invoke one Lambda function. However, this function can invoke other functions it requires.<br>For more information, see [Customizing document metadata during the ingestion process](https://docs.aws.amazon.com/kendra/latest/dg/custom-document-enrichment.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvocationCondition` | [DocumentAttributeCondition](shapes-1.md#documentattributecondition) | no |  | The condition used for when a Lambda function should be invoked.<br>For example, you can specify a condition that if there are empty date-time values, then Amazon Kendra should invoke a function that inserts the current date-time. |
| `LambdaArn` | string | yes | length 1..2048; pattern `^/arn:aws[a-zA-Z-]*:lambda:[a-z]+-[a-z]+-[0-9]:[0-9]{12}:function:[a-zA-Z0-9-_]+(\/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})?(:[a-zA-Z0-9-_]+)?/$` | The Amazon Resource Name (ARN) of an IAM role with permission to run a Lambda function during ingestion. For more information, see [an IAM roles for Amazon Kendra](https://docs.aws.amazon.com/kendra/latest/dg/iam-roles.html). |
| `S3Bucket` | string | yes | length 3..63; pattern `^[a-z0-9][\.\-a-z0-9]{1,61}[a-z0-9]$` | Stores the original, raw documents or the structured, parsed documents before and after altering them. For more information, see [Data contracts for Lambda functions](https://docs.aws.amazon.com/kendra/latest/dg/custom-document-enrichment.html#cde-data-contracts-lambda). |

### IndexConfigurationSummary

- Kind: structure
- Summary information on the configuration of an index.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The name of the index. |
| `Id` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | A identifier for the index. Use this to identify the index when you are using APIs such as `Query`, `DescribeIndex`, `UpdateIndex`, and `DeleteIndex`. |
| `Edition` | [IndexEdition](shapes-1.md#indexedition) | no |  | Indicates whether the index is a Enterprise Edition index or a Developer Edition index. |
| `CreatedAt` | timestamp | yes |  | The Unix timestamp when the index was created. |
| `UpdatedAt` | timestamp | yes |  | The Unix timestamp when the index was last updated. |
| `Status` | [IndexStatus](shapes-1.md#indexstatus) | yes |  | The current status of the index. When the status is `ACTIVE`, the index is ready to search. |

### IndexEdition

- Kind: enum

| Value | Description |
|---|---|
| `DEVELOPER_EDITION` |  |
| `ENTERPRISE_EDITION` |  |
| `GEN_AI_ENTERPRISE_EDITION` |  |

### IndexStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `FAILED` |  |
| `UPDATING` |  |
| `SYSTEM_UPDATING` |  |

### InlineCustomDocumentEnrichmentConfiguration

- Kind: structure
- Provides the configuration information for applying basic logic to alter document metadata and content when ingesting documents into Amazon Kendra. To apply advanced logic, to go beyond what you can do with basic logic, see [HookConfiguration](https://docs.aws.amazon.com/kendra/latest/dg/API_HookConfiguration.html).<br>For more information, see [Customizing document metadata during the ingestion process](https://docs.aws.amazon.com/kendra/latest/dg/custom-document-enrichment.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Condition` | [DocumentAttributeCondition](shapes-1.md#documentattributecondition) | no |  | Configuration of the condition used for the target document attribute or metadata field when ingesting documents into Amazon Kendra. |
| `Target` | [DocumentAttributeTarget](shapes-1.md#documentattributetarget) | no |  | Configuration of the target document attribute or metadata field when ingesting documents into Amazon Kendra. You can also include a value. |
| `DocumentContentDeletion` | boolean | no | model default `false` | `TRUE` to delete content if the condition used for the target attribute is met. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An issue occurred with the internal server used for your Amazon Kendra service. Please wait a few minutes and try again, or contact [Support](http://aws.amazon.com/contact-us/) for help.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^\P{C}*$` |  |

### Interval

- Kind: enum

| Value | Description |
|---|---|
| `THIS_MONTH` |  |
| `THIS_WEEK` |  |
| `ONE_WEEK_AGO` |  |
| `TWO_WEEKS_AGO` |  |
| `ONE_MONTH_AGO` |  |
| `TWO_MONTHS_AGO` |  |

### InvalidRequestException

- Kind: structure (error, client, HTTP 400)
- The input to the request is not valid. Please provide the correct input and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..2048; pattern `^\P{C}*$` |  |

### IssueSubEntity

- Kind: enum

| Value | Description |
|---|---|
| `COMMENTS` |  |
| `ATTACHMENTS` |  |
| `WORKLOGS` |  |

### JiraConfiguration

- Kind: structure
- Provides the configuration information to connect to Jira as your data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JiraAccountUrl` | string | yes | length 1..2048; pattern `^https:\/\/[a-zA-Z0-9_\-\.]+(\.atlassian\.net\/)$` | The URL of the Jira account. For example, company.atlassian.net. |
| `SecretArn` | string | yes | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of a secret in Secrets Manager contains the key-value pairs required to connect to your Jira data source. The secret must contain a JSON structure with the following keys:<br>- jiraId—The Jira user name or email.<br>- jiraCredentials—The Jira API token. For more information, see [Using a Jira data source](https://docs.aws.amazon.com/kendra/latest/dg/data-source-jira.html). |
| `UseChangeLog` | boolean | no | model default `false` | `TRUE` to use the Jira change log to determine which documents require updating in the index. Depending on the change log's size, it may take longer for Amazon Kendra to use the change log than to scan all of your documents in Jira. |
| `Project` | list<string> | no |  | Specify which projects to crawl in your Jira data source. You can specify one or more Jira project IDs. |
| `IssueType` | list<string> | no |  | Specify which issue types to crawl in your Jira data source. You can specify one or more of these options to crawl. |
| `Status` | list<string> | no |  | Specify which statuses to crawl in your Jira data source. You can specify one or more of these options to crawl. |
| `IssueSubEntityFilter` | list<[IssueSubEntity](shapes-1.md#issuesubentity)> | no | length 0..3 | Specify whether to crawl comments, attachments, and work logs. You can specify one or more of these options. |
| `AttachmentFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map attributes or field names of Jira attachments to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Jira fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Jira data source field names must exist in your Jira custom metadata. |
| `CommentFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map attributes or field names of Jira comments to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Jira fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Jira data source field names must exist in your Jira custom metadata. |
| `IssueFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map attributes or field names of Jira issues to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Jira fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Jira data source field names must exist in your Jira custom metadata. |
| `ProjectFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map attributes or field names of Jira projects to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Jira fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Jira data source field names must exist in your Jira custom metadata. |
| `WorkLogFieldMappings` | list<[DataSourceToIndexFieldMapping](shapes-1.md#datasourcetoindexfieldmapping)> | no | length 1..100 | A list of `DataSourceToIndexFieldMapping` objects that map attributes or field names of Jira work logs to Amazon Kendra index field names. To create custom fields, use the `UpdateIndex` API before you map to Jira fields. For more information, see [Mapping data source fields](https://docs.aws.amazon.com/kendra/latest/dg/field-mapping.html). The Jira data source field names must exist in your Jira custom metadata. |
| `InclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to include certain file paths, file names, and file types in your Jira data source. Files that match the patterns are included in the index. Files that don't match the patterns are excluded from the index. If a file matches both an inclusion pattern and an exclusion pattern, the exclusion pattern takes precedence and the file isn't included in the index. |
| `ExclusionPatterns` | list<string> | no | length 0..250 | A list of regular expression patterns to exclude certain file paths, file names, and file types in your Jira data source. Files that match the patterns are excluded from the index. Files that don’t match the patterns are included in the index. If a file matches both an inclusion pattern and an exclusion pattern, the exclusion pattern takes precedence and the file isn't included in the index. |
| `VpcConfiguration` | [DataSourceVpcConfiguration](shapes-1.md#datasourcevpcconfiguration) | no |  | Configuration information for an Amazon Virtual Private Cloud to connect to your Jira. For more information, see [Configuring a VPC](https://docs.aws.amazon.com/kendra/latest/dg/vpc-configuration.html). |

### JsonTokenTypeConfiguration

- Kind: structure
- Provides the configuration information for the JSON token type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserNameAttributeField` | string | yes | length 1..2048 | The user name attribute field. |
| `GroupAttributeField` | string | yes | length 1..2048 | The group attribute field. |

### JwtTokenTypeConfiguration

- Kind: structure
- Provides the configuration information for the JWT token type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyLocation` | [KeyLocation](shapes-1.md#keylocation) | yes |  | The location of the key. |
| `URL` | string | no | length 1..2048; pattern `^(https?\|ftp\|file):\/\/([^\s]*)$` | The signing key URL. |
| `SecretManagerArn` | string | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (arn) of the secret. |
| `UserNameAttributeField` | string | no | length 1..100; pattern `^\P{C}*$` | The user name attribute field. |
| `GroupAttributeField` | string | no | length 1..100; pattern `^\P{C}*$` | The group attribute field. |
| `Issuer` | string | no | length 1..65; pattern `^\P{C}*$` | The issuer of the token. |
| `ClaimRegex` | string | no | length 1..100; pattern `^\P{C}*$` | The regular expression that identifies the claim. |

### KeyLocation

- Kind: enum

| Value | Description |
|---|---|
| `URL` |  |
| `SECRET_MANAGER` |  |

### MemberGroup

- Kind: structure
- The sub groups that belong to a group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupId` | string | yes | length 1..1024; pattern `^\P{C}*$` | The identifier of the sub group you want to map to a group. |
| `DataSourceId` | string | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the data source for the sub group you want to map to a group. |

### MemberUser

- Kind: structure
- The users that belong to a group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UserId` | string | yes | length 1..1024; pattern `^\P{C}*$` | The identifier of the user you want to map to a group. |

### MetricType

- Kind: enum

| Value | Description |
|---|---|
| `QUERIES_BY_COUNT` |  |
| `QUERIES_BY_ZERO_CLICK_RATE` |  |
| `QUERIES_BY_ZERO_RESULT_RATE` |  |
| `DOCS_BY_CLICK_COUNT` |  |
| `AGG_QUERY_DOC_METRICS` |  |
| `TREND_QUERY_DOC_METRICS` |  |

### MissingAttributeKeyStrategy

- Kind: enum

| Value | Description |
|---|---|
| `IGNORE` |  |
| `COLLAPSE` |  |
| `EXPAND` |  |

### Mode

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `LEARN_ONLY` |  |

### Order

- Kind: enum

| Value | Description |
|---|---|
| `ASCENDING` |  |
| `DESCENDING` |  |

### Persona

- Kind: enum

| Value | Description |
|---|---|
| `OWNER` |  |
| `VIEWER` |  |

### PersonasSummary

- Kind: structure
- Summary information for users or groups in your IAM Identity Center identity source. This applies to users and groups with specific permissions that define their level of access to your Amazon Kendra experience. You can create an Amazon Kendra experience such as a search application. For more information on creating a search application experience, see [Building a search experience with no code](https://docs.aws.amazon.com/kendra/latest/dg/deploying-search-experience-no-code.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EntityId` | string | no | length 1..47; pattern `^([0-9a-f]{10}-\|)[A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12}$` | The identifier of a user or group in your IAM Identity Center identity source. For example, a user ID could be an email. |
| `Persona` | [Persona](shapes-1.md#persona) | no |  | The persona that defines the specific permissions of the user or group in your IAM Identity Center identity source. The available personas or access roles are `Owner` and `Viewer`. For more information on these personas, see [Providing access to your search page](https://docs.aws.amazon.com/kendra/latest/dg/deploying-search-experience-no-code.html#access-search-experience). |
| `CreatedAt` | timestamp | no |  | The Unix timestamp when the summary information was created. |
| `UpdatedAt` | timestamp | no |  | The Unix timestamp when the summary information was last updated. |

### PrincipalMappingStatus

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |
| `SUCCEEDED` |  |
| `PROCESSING` |  |
| `DELETING` |  |
| `DELETED` |  |

### PrincipalType

- Kind: enum

| Value | Description |
|---|---|
| `USER` |  |
| `GROUP` |  |

### ProxyConfiguration

- Kind: structure
- Provides the configuration information for a web proxy to connect to website hosts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Host` | string | yes | length 1..253; pattern `^([^\s]*)$` | The name of the website host you want to connect to via a web proxy server.<br>For example, the host name of https://a.example.com/page1.html is "a.example.com". |
| `Port` | integer | yes | range 1..65535 | The port number of the website host you want to connect to via a web proxy server.<br>For example, the port for https://a.example.com/page1.html is 443, the standard port for HTTPS. |
| `Credentials` | string | no | length 1..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an Secrets Manager secret. You create a secret to store your credentials in [Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html)<br>The credentials are optional. You use a secret if web proxy credentials are required to connect to a website host. Amazon Kendra currently support basic authentication to connect to a web proxy server. The secret stores your credentials. |

### QueryIdentifiersEnclosingOption

- Kind: enum

| Value | Description |
|---|---|
| `DOUBLE_QUOTES` |  |
| `NONE` |  |

### QueryResultFormat

- Kind: enum

| Value | Description |
|---|---|
| `TABLE` |  |
| `TEXT` |  |

### QueryResultType

- Kind: enum

| Value | Description |
|---|---|
| `DOCUMENT` |  |
| `QUESTION_ANSWER` |  |
| `ANSWER` |  |

### QuerySuggestionsBlockListStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `CREATING` |  |
| `DELETING` |  |
| `UPDATING` |  |
| `ACTIVE_BUT_UPDATE_FAILED` |  |
| `FAILED` |  |

### QuerySuggestionsBlockListSummary

- Kind: structure
- Summary information on a query suggestions block list.<br>This includes information on the block list ID, block list name, when the block list was created, when the block list was last updated, and the count of block words/phrases in the block list.<br>For information on the current quota limits for block lists, see [Quotas for Amazon Kendra](https://docs.aws.amazon.com/kendra/latest/dg/quotas.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of a block list. |
| `Name` | string | no | length 1..100; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the block list. |
| `Status` | [QuerySuggestionsBlockListStatus](shapes-1.md#querysuggestionsblockliststatus) | no |  | The status of the block list. |
| `CreatedAt` | timestamp | no |  | The Unix timestamp when the block list was created. |
| `UpdatedAt` | timestamp | no |  | The Unix timestamp when the block list was last updated. |
| `ItemCount` | integer | no |  | The number of items in the block list file. |

### QuerySuggestionsStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `UPDATING` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kendra/service/2019-02-03/kendra-2019-02-03.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: `FsxConfiguration` (legacy connector): the source documentation states "Support for connectors configured using the older architecture is scheduled to end by June 2024." and that Amazon Kendra now supports an upgraded Amazon FSx Windows connector, so use `TemplateConfiguration` instead (see the `DataSourceConfiguration` member `FsxConfiguration`).

## Related

- [README](README.md)
