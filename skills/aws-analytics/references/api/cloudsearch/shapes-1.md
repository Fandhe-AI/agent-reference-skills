---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudsearch/service/2013-01-01/cloudsearch-2013-01-01.json
---

# Amazon CloudSearch data types (cloudsearch)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cloudsearch`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudsearch/service/2013-01-01/cloudsearch-2013-01-01.json#L4057-L4067 (shape `ServiceEndpoint`, lines 4057-4067 of the model file, verbatim):

```json
    "com.amazonaws.cloudsearch#ServiceEndpoint": {
      "type": "structure",
      "members": {
        "Endpoint": {
          "target": "com.amazonaws.cloudsearch#ServiceUrl"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The endpoint to which service requests can be submitted.</p>"
      }
    },
```

## Options / Props

### AccessPoliciesStatus

- Kind: structure
- The configured access rules for the domain's document and search endpoints, and the current status of those rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | string | yes |  |  |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  |  |

### AlgorithmicStemming

- Kind: enum

| Value | Description |
|---|---|
| `none` |  |
| `minimal` |  |
| `light` |  |
| `full` |  |

### AnalysisOptions

- Kind: structure
- Synonyms, stopwords, and stemming options for an analysis scheme. Includes tokenization dictionary for Japanese.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Synonyms` | string | no |  | A JSON object that defines synonym groups and aliases. A synonym group is an array of arrays, where each sub-array is a group of terms where each term in the group is considered a synonym of every other term in the group. The aliases value is an object that contains a collection of string:value pairs where the string specifies a term and the array of values specifies each of the aliases for that term. An alias is considered a synonym of the specified term, but the term is not considered a synonym of the alias. For more information about specifying synonyms, see [Synonyms](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/configuring-analysis-schemes.html#synonyms) in the Amazon CloudSearch Developer Guide. |
| `Stopwords` | string | no |  | A JSON array of terms to ignore during indexing and searching. For example, `["a", "an", "the", "of"]`. The stopwords dictionary must explicitly list each word you want to ignore. Wildcards and regular expressions are not supported. |
| `StemmingDictionary` | string | no |  | A JSON object that contains a collection of string:value pairs that each map a term to its stem. For example, `{"term1": "stem1", "term2": "stem2", "term3": "stem3"}`. The stemming dictionary is applied in addition to any algorithmic stemming. This enables you to override the results of the algorithmic stemming to correct specific cases of overstemming or understemming. The maximum size of a stemming dictionary is 500 KB. |
| `JapaneseTokenizationDictionary` | string | no |  | A JSON array that contains a collection of terms, tokens, readings and part of speech for Japanese Tokenizaiton. The Japanese tokenization dictionary enables you to override the default tokenization for selected terms. This is only valid for Japanese language fields. |
| `AlgorithmicStemming` | [AlgorithmicStemming](shapes-1.md#algorithmicstemming) | no |  | The level of algorithmic stemming to perform: `none`, `minimal`, `light`, or `full`. The available levels vary depending on the language. For more information, see [Language Specific Text Processing Settings](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/text-processing.html#text-processing-settings) in the Amazon CloudSearch Developer Guide |

### AnalysisScheme

- Kind: structure
- Configuration information for an analysis scheme. Each analysis scheme has a unique name and specifies the language of the text to be processed. The following options can be configured for an analysis scheme: `Synonyms`, `Stopwords`, `StemmingDictionary`, `JapaneseTokenizationDictionary` and `AlgorithmicStemming`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnalysisSchemeName` | string | yes | length 1..64; pattern `^[a-z][a-z0-9_]*$` |  |
| `AnalysisSchemeLanguage` | [AnalysisSchemeLanguage](shapes-1.md#analysisschemelanguage) | yes |  |  |
| `AnalysisOptions` | [AnalysisOptions](shapes-1.md#analysisoptions) | no |  |  |

### AnalysisSchemeLanguage

- Kind: enum
- An [IETF RFC 4646](http://tools.ietf.org/html/rfc4646) language code or `mul` for multiple languages.

| Value | Description |
|---|---|
| `ar` |  |
| `bg` |  |
| `ca` |  |
| `cs` |  |
| `da` |  |
| `de` |  |
| `el` |  |
| `en` |  |
| `es` |  |
| `eu` |  |
| `fa` |  |
| `fi` |  |
| `fr` |  |
| `ga` |  |
| `gl` |  |
| `he` |  |
| `hi` |  |
| `hu` |  |
| `hy` |  |
| `id` |  |
| `it` |  |
| `ja` |  |
| `ko` |  |
| `lv` |  |
| `mul` |  |
| `nl` |  |
| `no` |  |
| `pt` |  |
| `ro` |  |
| `ru` |  |
| `sv` |  |
| `th` |  |
| `tr` |  |
| `zh-Hans` |  |
| `zh-Hant` |  |

### AnalysisSchemeStatus

- Kind: structure
- The status and configuration of an `AnalysisScheme`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [AnalysisScheme](shapes-1.md#analysisscheme) | yes |  |  |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  |  |

### AvailabilityOptionsStatus

- Kind: structure
- The status and configuration of the domain's availability options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | boolean | yes | model default `false` | The availability options configured for the domain. |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  |  |

### BaseException

- Kind: structure (error, client)
- An error occurred while processing the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  |  |
| `Message` | string | no |  |  |

### DateArrayOptions

- Kind: structure
- Options for a field that contains an array of dates. Present if `IndexFieldType` specifies the field is of type `date-array`. All options are enabled by default.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultValue` | string | no | length 0..1024 | A value to use for the field if the field isn't specified for a document. |
| `SourceFields` | string | no | pattern `^\s*[a-z*][a-z0-9_]*\*?\s*(,\s*[a-z*][a-z0-9_]*\*?\s*)*$` | A list of source fields to map to the field. |
| `FacetEnabled` | boolean | no |  | Whether facet information can be returned for the field. |
| `SearchEnabled` | boolean | no |  | Whether the contents of the field are searchable. |
| `ReturnEnabled` | boolean | no |  | Whether the contents of the field can be returned in the search results. |

### DateOptions

- Kind: structure
- Options for a date field. Dates and times are specified in UTC (Coordinated Universal Time) according to IETF RFC3339: yyyy-mm-ddT00:00:00Z. Present if `IndexFieldType` specifies the field is of type `date`. All options are enabled by default.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultValue` | string | no | length 0..1024 | A value to use for the field if the field isn't specified for a document. |
| `SourceField` | string | no | length 1..64; pattern `^[a-z][a-z0-9_]*$` |  |
| `FacetEnabled` | boolean | no |  | Whether facet information can be returned for the field. |
| `SearchEnabled` | boolean | no |  | Whether the contents of the field are searchable. |
| `ReturnEnabled` | boolean | no |  | Whether the contents of the field can be returned in the search results. |
| `SortEnabled` | boolean | no |  | Whether the field can be used to sort the search results. |

### DisabledOperationException

- Kind: structure (error, client, HTTP 409)
- The request was rejected because it attempted an operation which is not enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  |  |
| `Message` | string | no |  |  |

### DocumentSuggesterOptions

- Kind: structure
- Options for a search suggester.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceField` | string | yes | length 1..64; pattern `^[a-z][a-z0-9_]*$` | The name of the index field you want to use for suggestions. |
| `FuzzyMatching` | [SuggesterFuzzyMatching](shapes-1.md#suggesterfuzzymatching) | no |  | The level of fuzziness allowed when suggesting matches for a string: `none`, `low`, or `high`. With none, the specified string is treated as an exact prefix. With low, suggestions must differ from the specified string by no more than one character. With high, suggestions can differ by up to two characters. The default is none. |
| `SortExpression` | string | no |  | An expression that computes a score for each suggestion to control how they are sorted. The scores are rounded to the nearest integer, with a floor of 0 and a ceiling of 2^31-1. A document's relevance score is not computed for suggestions, so sort expressions cannot reference the `_score` value. To sort suggestions using a numeric field or existing expression, simply specify the name of the field or expression. If no expression is configured for the suggester, the suggestions are sorted with the closest matches listed first. |

### DomainEndpointOptions

- Kind: structure
- The domain's endpoint options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnforceHTTPS` | boolean | no |  | Whether the domain is HTTPS only enabled. |
| `TLSSecurityPolicy` | [TLSSecurityPolicy](shapes-1.md#tlssecuritypolicy) | no |  | The minimum required TLS version |

### DomainEndpointOptionsStatus

- Kind: structure
- The configuration and status of the domain's endpoint options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [DomainEndpointOptions](shapes-1.md#domainendpointoptions) | yes |  | The domain endpoint options configured for the domain. |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  | The status of the configured domain endpoint options. |

### DomainStatus

- Kind: structure
- The current status of the search domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainId` | string | yes | length 1..64 |  |
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` |  |
| `ARN` | string | no |  |  |
| `Created` | boolean | no |  | True if the search domain is created. It can take several minutes to initialize a domain when CreateDomain is called. Newly created search domains are returned from DescribeDomains with a false value for Created until domain creation is complete. |
| `Deleted` | boolean | no |  | True if the search domain has been deleted. The system must clean up resources dedicated to the search domain when DeleteDomain is called. Newly deleted search domains are returned from DescribeDomains with a true value for IsDeleted for several minutes until resource cleanup is complete. |
| `DocService` | [ServiceEndpoint](shapes-1.md#serviceendpoint) | no |  | The service endpoint for updating documents in a search domain. |
| `SearchService` | [ServiceEndpoint](shapes-1.md#serviceendpoint) | no |  | The service endpoint for requesting search results from a search domain. |
| `RequiresIndexDocuments` | boolean | yes |  | True if IndexDocuments needs to be called to activate the current domain configuration. |
| `Processing` | boolean | no |  | True if processing is being done to activate the current domain configuration. |
| `SearchInstanceType` | string | no |  | The instance type that is being used to process search requests. |
| `SearchPartitionCount` | integer | no | range 1.. | The number of partitions across which the search index is spread. |
| `SearchInstanceCount` | integer | no | range 1.. | The number of search instances that are available to process search requests. |
| `Limits` | [Limits](shapes-1.md#limits) | no |  |  |

### DoubleArrayOptions

- Kind: structure
- Options for a field that contains an array of double-precision 64-bit floating point values. Present if `IndexFieldType` specifies the field is of type `double-array`. All options are enabled by default.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultValue` | double | no |  | A value to use for the field if the field isn't specified for a document. |
| `SourceFields` | string | no | pattern `^\s*[a-z*][a-z0-9_]*\*?\s*(,\s*[a-z*][a-z0-9_]*\*?\s*)*$` | A list of source fields to map to the field. |
| `FacetEnabled` | boolean | no |  | Whether facet information can be returned for the field. |
| `SearchEnabled` | boolean | no |  | Whether the contents of the field are searchable. |
| `ReturnEnabled` | boolean | no |  | Whether the contents of the field can be returned in the search results. |

### DoubleOptions

- Kind: structure
- Options for a double-precision 64-bit floating point field. Present if `IndexFieldType` specifies the field is of type `double`. All options are enabled by default.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultValue` | double | no |  | A value to use for the field if the field isn't specified for a document. This can be important if you are using the field in an expression and that field is not present in every document. |
| `SourceField` | string | no | length 1..64; pattern `^[a-z][a-z0-9_]*$` | The name of the source field to map to the field. |
| `FacetEnabled` | boolean | no |  | Whether facet information can be returned for the field. |
| `SearchEnabled` | boolean | no |  | Whether the contents of the field are searchable. |
| `ReturnEnabled` | boolean | no |  | Whether the contents of the field can be returned in the search results. |
| `SortEnabled` | boolean | no |  | Whether the field can be used to sort the search results. |

### Expression

- Kind: structure
- A named expression that can be evaluated at search time. Can be used to sort the search results, define other expressions, or return computed information in the search results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExpressionName` | string | yes | length 1..64; pattern `^[a-z][a-z0-9_]*$` |  |
| `ExpressionValue` | string | yes | length 1..10240 |  |

### ExpressionStatus

- Kind: structure
- The value of an `Expression` and its current status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [Expression](shapes-1.md#expression) | yes |  | The expression that is evaluated for sorting while processing a search request. |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  |  |

### IndexField

- Kind: structure
- Configuration information for a field in the index, including its name, type, and options. The supported options depend on the `IndexFieldType`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexFieldName` | string | yes | length 1..64; pattern `^([a-z][a-z0-9_]*\*?\|\*[a-z0-9_]*)$` | A string that represents the name of an index field. CloudSearch supports regular index fields as well as dynamic fields. A dynamic field's name defines a pattern that begins or ends with a wildcard. Any document fields that don't map to a regular index field but do match a dynamic field's pattern are configured with the dynamic field's indexing options.<br>Regular field names begin with a letter and can contain the following characters: a-z (lowercase), 0-9, and \_ (underscore). Dynamic field names must begin or end with a wildcard (\*). The wildcard can also be the only character in a dynamic field name. Multiple wildcards, and wildcards embedded within a string are not supported.<br>The name `score` is reserved and cannot be used as a field name. To reference a document's ID, you can use the name `_id`. |
| `IndexFieldType` | [IndexFieldType](shapes-1.md#indexfieldtype) | yes |  |  |
| `IntOptions` | [IntOptions](shapes-1.md#intoptions) | no |  |  |
| `DoubleOptions` | [DoubleOptions](shapes-1.md#doubleoptions) | no |  |  |
| `LiteralOptions` | [LiteralOptions](shapes-1.md#literaloptions) | no |  |  |
| `TextOptions` | [TextOptions](shapes-1.md#textoptions) | no |  |  |
| `DateOptions` | [DateOptions](shapes-1.md#dateoptions) | no |  |  |
| `LatLonOptions` | [LatLonOptions](shapes-1.md#latlonoptions) | no |  |  |
| `IntArrayOptions` | [IntArrayOptions](shapes-1.md#intarrayoptions) | no |  |  |
| `DoubleArrayOptions` | [DoubleArrayOptions](shapes-1.md#doublearrayoptions) | no |  |  |
| `LiteralArrayOptions` | [LiteralArrayOptions](shapes-1.md#literalarrayoptions) | no |  |  |
| `TextArrayOptions` | [TextArrayOptions](shapes-1.md#textarrayoptions) | no |  |  |
| `DateArrayOptions` | [DateArrayOptions](shapes-1.md#datearrayoptions) | no |  |  |

### IndexFieldStatus

- Kind: structure
- The value of an `IndexField` and its current status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [IndexField](shapes-1.md#indexfield) | yes |  |  |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  |  |

### IndexFieldType

- Kind: enum
- The type of field. The valid options for a field depend on the field type. For more information about the supported field types, see [Configuring Index Fields](http://docs.aws.amazon.com/cloudsearch/latest/developerguide/configuring-index-fields.html) in the Amazon CloudSearch Developer Guide.

| Value | Description |
|---|---|
| `int` |  |
| `double` |  |
| `literal` |  |
| `text` |  |
| `date` |  |
| `latlon` |  |
| `int-array` |  |
| `double-array` |  |
| `literal-array` |  |
| `text-array` |  |
| `date-array` |  |

### IntArrayOptions

- Kind: structure
- Options for a field that contains an array of 64-bit signed integers. Present if `IndexFieldType` specifies the field is of type `int-array`. All options are enabled by default.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultValue` | long | no |  | A value to use for the field if the field isn't specified for a document. |
| `SourceFields` | string | no | pattern `^\s*[a-z*][a-z0-9_]*\*?\s*(,\s*[a-z*][a-z0-9_]*\*?\s*)*$` | A list of source fields to map to the field. |
| `FacetEnabled` | boolean | no |  | Whether facet information can be returned for the field. |
| `SearchEnabled` | boolean | no |  | Whether the contents of the field are searchable. |
| `ReturnEnabled` | boolean | no |  | Whether the contents of the field can be returned in the search results. |

### IntOptions

- Kind: structure
- Options for a 64-bit signed integer field. Present if `IndexFieldType` specifies the field is of type `int`. All options are enabled by default.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultValue` | long | no |  | A value to use for the field if the field isn't specified for a document. This can be important if you are using the field in an expression and that field is not present in every document. |
| `SourceField` | string | no | length 1..64; pattern `^[a-z][a-z0-9_]*$` | The name of the source field to map to the field. |
| `FacetEnabled` | boolean | no |  | Whether facet information can be returned for the field. |
| `SearchEnabled` | boolean | no |  | Whether the contents of the field are searchable. |
| `ReturnEnabled` | boolean | no |  | Whether the contents of the field can be returned in the search results. |
| `SortEnabled` | boolean | no |  | Whether the field can be used to sort the search results. |

### InternalException

- Kind: structure (error, server, HTTP 500)
- An internal error occurred while processing the request. If this problem persists, report an issue from the [Service Health Dashboard](http://status.aws.amazon.com/).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  |  |
| `Message` | string | no |  |  |

### InvalidTypeException

- Kind: structure (error, client, HTTP 409)
- The request was rejected because it specified an invalid type definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  |  |
| `Message` | string | no |  |  |

### LatLonOptions

- Kind: structure
- Options for a latlon field. A latlon field contains a location stored as a latitude and longitude value pair. Present if `IndexFieldType` specifies the field is of type `latlon`. All options are enabled by default.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultValue` | string | no | length 0..1024 | A value to use for the field if the field isn't specified for a document. |
| `SourceField` | string | no | length 1..64; pattern `^[a-z][a-z0-9_]*$` |  |
| `FacetEnabled` | boolean | no |  | Whether facet information can be returned for the field. |
| `SearchEnabled` | boolean | no |  | Whether the contents of the field are searchable. |
| `ReturnEnabled` | boolean | no |  | Whether the contents of the field can be returned in the search results. |
| `SortEnabled` | boolean | no |  | Whether the field can be used to sort the search results. |

### LimitExceededException

- Kind: structure (error, client, HTTP 409)
- The request was rejected because a resource limit has already been met.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  |  |
| `Message` | string | no |  |  |

### Limits

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaximumReplicationCount` | integer | yes | range 1.. |  |
| `MaximumPartitionCount` | integer | yes | range 1.. |  |

### LiteralArrayOptions

- Kind: structure
- Options for a field that contains an array of literal strings. Present if `IndexFieldType` specifies the field is of type `literal-array`. All options are enabled by default.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultValue` | string | no | length 0..1024 | A value to use for the field if the field isn't specified for a document. |
| `SourceFields` | string | no | pattern `^\s*[a-z*][a-z0-9_]*\*?\s*(,\s*[a-z*][a-z0-9_]*\*?\s*)*$` | A list of source fields to map to the field. |
| `FacetEnabled` | boolean | no |  | Whether facet information can be returned for the field. |
| `SearchEnabled` | boolean | no |  | Whether the contents of the field are searchable. |
| `ReturnEnabled` | boolean | no |  | Whether the contents of the field can be returned in the search results. |

### LiteralOptions

- Kind: structure
- Options for literal field. Present if `IndexFieldType` specifies the field is of type `literal`. All options are enabled by default.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultValue` | string | no | length 0..1024 | A value to use for the field if the field isn't specified for a document. |
| `SourceField` | string | no | length 1..64; pattern `^[a-z][a-z0-9_]*$` |  |
| `FacetEnabled` | boolean | no |  | Whether facet information can be returned for the field. |
| `SearchEnabled` | boolean | no |  | Whether the contents of the field are searchable. |
| `ReturnEnabled` | boolean | no |  | Whether the contents of the field can be returned in the search results. |
| `SortEnabled` | boolean | no |  | Whether the field can be used to sort the search results. |

### OptionState

- Kind: enum
- The state of processing a change to an option. One of:<br>- RequiresIndexDocuments: The option's latest value will not be deployed until IndexDocuments has been called and indexing is complete.<br>- Processing: The option's latest value is in the process of being activated.<br>- Active: The option's latest value is fully deployed.<br>- FailedToValidate: The option value is not compatible with the domain's data and cannot be used to index the data. You must either modify the option value or update or remove the incompatible documents.

| Value | Description |
|---|---|
| `RequiresIndexDocuments` |  |
| `Processing` |  |
| `Active` |  |
| `FailedToValidate` |  |

### OptionStatus

- Kind: structure
- The status of domain configuration option.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationDate` | timestamp | yes |  | A timestamp for when this option was created. |
| `UpdateDate` | timestamp | yes |  | A timestamp for when this option was last updated. |
| `UpdateVersion` | integer | no | range 0..; model default `0` | A unique integer that indicates when this option was last updated. |
| `State` | [OptionState](shapes-1.md#optionstate) | yes |  | The state of processing a change to an option. Possible values:<br>- `RequiresIndexDocuments`: the option's latest value will not be deployed until IndexDocuments has been called and indexing is complete.<br>- `Processing`: the option's latest value is in the process of being activated.<br>- `Active`: the option's latest value is completely deployed.<br>- `FailedToValidate`: the option value is not compatible with the domain's data and cannot be used to index the data. You must either modify the option value or update or remove the incompatible documents. |
| `PendingDeletion` | boolean | no |  | Indicates that the option will be deleted once processing is complete. |

### PartitionInstanceType

- Kind: enum
- The instance type (such as `search.m1.small`) on which an index partition is hosted.

| Value | Description |
|---|---|
| `search.m1.small` |  |
| `search.m1.large` |  |
| `search.m2.xlarge` |  |
| `search.m2.2xlarge` |  |
| `search.m3.medium` |  |
| `search.m3.large` |  |
| `search.m3.xlarge` |  |
| `search.m3.2xlarge` |  |
| `search.small` |  |
| `search.medium` |  |
| `search.large` |  |
| `search.xlarge` |  |
| `search.2xlarge` |  |
| `search.previousgeneration.small` |  |
| `search.previousgeneration.large` |  |
| `search.previousgeneration.xlarge` |  |
| `search.previousgeneration.2xlarge` |  |

### ResourceAlreadyExistsException

- Kind: structure (error, client, HTTP 409)
- The request was rejected because it attempted to create a resource that already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  |  |
| `Message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 409)
- The request was rejected because it attempted to reference a resource that does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  |  |
| `Message` | string | no |  |  |

### ScalingParameters

- Kind: structure
- The desired instance type and desired number of replicas of each index partition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DesiredInstanceType` | [PartitionInstanceType](shapes-1.md#partitioninstancetype) | no |  | The instance type that you want to preconfigure for your domain. For example, `search.m1.small`. |
| `DesiredReplicationCount` | integer | no | range 0..; model default `0` | The number of replicas you want to preconfigure for each index partition. |
| `DesiredPartitionCount` | integer | no | range 0..; model default `0` | The number of partitions you want to preconfigure for your domain. Only valid when you select `m2.2xlarge` as the desired instance type. |

### ScalingParametersStatus

- Kind: structure
- The status and configuration of a search domain's scaling parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [ScalingParameters](shapes-1.md#scalingparameters) | yes |  |  |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  |  |

### ServiceEndpoint

- Kind: structure
- The endpoint to which service requests can be submitted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Endpoint` | string | no |  |  |

### Suggester

- Kind: structure
- Configuration information for a search suggester. Each suggester has a unique name and specifies the text field you want to use for suggestions. The following options can be configured for a suggester: `FuzzyMatching`, `SortExpression`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SuggesterName` | string | yes | length 1..64; pattern `^[a-z][a-z0-9_]*$` |  |
| `DocumentSuggesterOptions` | [DocumentSuggesterOptions](shapes-1.md#documentsuggesteroptions) | yes |  |  |

### SuggesterFuzzyMatching

- Kind: enum

| Value | Description |
|---|---|
| `none` |  |
| `low` |  |
| `high` |  |

### SuggesterStatus

- Kind: structure
- The value of a `Suggester` and its current status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [Suggester](shapes-1.md#suggester) | yes |  |  |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  |  |

### TLSSecurityPolicy

- Kind: enum
- The minimum required TLS version.

| Value | Description |
|---|---|
| `Policy-Min-TLS-1-0-2019-07` |  |
| `Policy-Min-TLS-1-2-2019-07` |  |

### TextArrayOptions

- Kind: structure
- Options for a field that contains an array of text strings. Present if `IndexFieldType` specifies the field is of type `text-array`. A `text-array` field is always searchable. All options are enabled by default.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultValue` | string | no | length 0..1024 | A value to use for the field if the field isn't specified for a document. |
| `SourceFields` | string | no | pattern `^\s*[a-z*][a-z0-9_]*\*?\s*(,\s*[a-z*][a-z0-9_]*\*?\s*)*$` | A list of source fields to map to the field. |
| `ReturnEnabled` | boolean | no |  | Whether the contents of the field can be returned in the search results. |
| `HighlightEnabled` | boolean | no |  | Whether highlights can be returned for the field. |
| `AnalysisScheme` | string | no | pattern `^[\S]+$` | The name of an analysis scheme for a `text-array` field. |

### TextOptions

- Kind: structure
- Options for text field. Present if `IndexFieldType` specifies the field is of type `text`. A `text` field is always searchable. All options are enabled by default.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultValue` | string | no | length 0..1024 | A value to use for the field if the field isn't specified for a document. |
| `SourceField` | string | no | length 1..64; pattern `^[a-z][a-z0-9_]*$` |  |
| `ReturnEnabled` | boolean | no |  | Whether the contents of the field can be returned in the search results. |
| `SortEnabled` | boolean | no |  | Whether the field can be used to sort the search results. |
| `HighlightEnabled` | boolean | no |  | Whether highlights can be returned for the field. |
| `AnalysisScheme` | string | no | pattern `^[\S]+$` | The name of an analysis scheme for a `text` field. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because it has invalid parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  |  |
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudsearch/service/2013-01-01/cloudsearch-2013-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
