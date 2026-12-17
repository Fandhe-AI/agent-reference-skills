---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudsearch-domain/service/2013-01-01/cloudsearch-domain-2013-01-01.json
---

# Amazon CloudSearch Domain data types (cloudsearch-domain)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cloudsearch-domain`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudsearch-domain/service/2013-01-01/cloudsearch-domain-2013-01-01.json#L871-L884 (shape `BucketInfo`, lines 871-884 of the model file, verbatim):

```json
    "com.amazonaws.cloudsearchdomain#BucketInfo": {
      "type": "structure",
      "members": {
        "buckets": {
          "target": "com.amazonaws.cloudsearchdomain#BucketList",
          "traits": {
            "smithy.api#documentation": "<p>A list of the calculated facet values and counts.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>A container for the calculated facet values and counts.</p>"
      }
    },
```

## Options / Props

### Bucket

- Kind: structure
- A container for facet information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | no |  | The facet value being counted. |
| `count` | long | no | model default `0` | The number of hits that contain the facet value in the specified facet field. |

### BucketInfo

- Kind: structure
- A container for the calculated facet values and counts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `buckets` | list<[Bucket](shapes-1.md#bucket)> | no |  | A list of the calculated facet values and counts. |

### ContentType

- Kind: enum

| Value | Description |
|---|---|
| `application/json` |  |
| `application/xml` |  |

### DocumentServiceException

- Kind: structure (error, client)
- Information about any problems encountered while processing an upload request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | no |  | The return status of a document upload request, `error` or `success`. |
| `message` | string | no |  | The description of the errors returned by the document service. |

### DocumentServiceWarning

- Kind: structure
- A warning returned by the document service when an issue is discovered while processing an upload request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The description for a warning returned by the document service. |

### FieldStats

- Kind: structure
- The statistics for a field calculated in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `min` | string | no |  | The minimum value found in the specified field in the result set.<br>If the field is numeric (`int`, `int-array`, `double`, or `double-array`), `min` is the string representation of a double-precision 64-bit floating point value. If the field is `date` or `date-array`, `min` is the string representation of a date with the format specified in [IETF RFC3339](http://tools.ietf.org/html/rfc3339): yyyy-mm-ddTHH:mm:ss.SSSZ. |
| `max` | string | no |  | The maximum value found in the specified field in the result set.<br>If the field is numeric (`int`, `int-array`, `double`, or `double-array`), `max` is the string representation of a double-precision 64-bit floating point value. If the field is `date` or `date-array`, `max` is the string representation of a date with the format specified in [IETF RFC3339](http://tools.ietf.org/html/rfc3339): yyyy-mm-ddTHH:mm:ss.SSSZ. |
| `count` | long | no | model default `0` | The number of documents that contain a value in the specified field in the result set. |
| `missing` | long | no | model default `0` | The number of documents that do not contain a value in the specified field in the result set. |
| `sum` | double | no | model default `0` | The sum of the field values across the documents in the result set. `null` for date fields. |
| `sumOfSquares` | double | no | model default `0` | The sum of all field values in the result set squared. |
| `mean` | string | no |  | The average of the values found in the specified field in the result set.<br>If the field is numeric (`int`, `int-array`, `double`, or `double-array`), `mean` is the string representation of a double-precision 64-bit floating point value. If the field is `date` or `date-array`, `mean` is the string representation of a date with the format specified in [IETF RFC3339](http://tools.ietf.org/html/rfc3339): yyyy-mm-ddTHH:mm:ss.SSSZ. |
| `stddev` | double | no | model default `0` | The standard deviation of the values in the specified field in the result set. |

### Hit

- Kind: structure
- Information about a document that matches the search request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The document ID of a document that matches the search request. |
| `fields` | map<string, list<string>> | no |  | The fields returned from a document that matches the search request. |
| `exprs` | map<string, string> | no |  | The expressions returned from a document that matches the search request. |
| `highlights` | map<string, string> | no |  | The highlights returned from a document that matches the search request. |

### Hits

- Kind: structure
- The collection of documents that match the search request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `found` | long | no | model default `0` | The total number of documents that match the search request. |
| `start` | long | no | model default `0` | The index of the first matching document. |
| `cursor` | string | no |  | A cursor that can be used to retrieve the next set of matching documents when you want to page through a large result set. |
| `hit` | list<[Hit](shapes-1.md#hit)> | no |  | A document that matches the search request. |

### QueryParser

- Kind: enum

| Value | Description |
|---|---|
| `simple` |  |
| `structured` |  |
| `lucene` |  |
| `dismax` |  |

### SearchException

- Kind: structure (error, client)
- Information about any problems encountered while processing a search request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error returned by the search service. |

### SearchStatus

- Kind: structure
- Contains the resource id (`rid`) and the time it took to process the request (`timems`).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timems` | long | no | model default `0` | How long it took to process the request, in milliseconds. |
| `rid` | string | no |  | The encrypted resource ID for the request. |

### SuggestModel

- Kind: structure
- Container for the suggestion information returned in a `SuggestResponse`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `query` | string | no |  | The query string specified in the suggest request. |
| `found` | long | no | model default `0` | The number of documents that were found to match the query string. |
| `suggestions` | list<[SuggestionMatch](shapes-1.md#suggestionmatch)> | no |  | The documents that match the query string. |

### SuggestStatus

- Kind: structure
- Contains the resource id (`rid`) and the time it took to process the request (`timems`).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timems` | long | no | model default `0` | How long it took to process the request, in milliseconds. |
| `rid` | string | no |  | The encrypted resource ID for the request. |

### SuggestionMatch

- Kind: structure
- An autocomplete suggestion that matches the query string specified in a `SuggestRequest`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `suggestion` | string | no |  | The string that matches the query string specified in the `SuggestRequest`. |
| `score` | long | no | model default `0` | The relevance score of a suggested match. |
| `id` | string | no |  | The document ID of the suggested document. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudsearch-domain/service/2013-01-01/cloudsearch-domain-2013-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
