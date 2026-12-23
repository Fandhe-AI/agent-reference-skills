---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json
---

# Amazon CloudFront data types (cloudfront) (part 2/4)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cloudfront`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json#L18935-L18947 (shape `MissingBody`, lines 18935-18947 of the model file, verbatim):

```json
    "com.amazonaws.cloudfront#MissingBody": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.cloudfront#string"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>This operation requires a body. Ensure that the body is present and the <code>Content-Type</code> header is set.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 400
      }
    },
```

## Options / Props

### AllowedMethods

- Kind: structure
- A complex type that controls which HTTP methods CloudFront processes and forwards to your Amazon S3 bucket or your custom origin. There are three choices:<br>- CloudFront forwards only `GET` and `HEAD` requests.<br>- CloudFront forwards only `GET`, `HEAD`, and `OPTIONS` requests.<br>- CloudFront forwards `GET, HEAD, OPTIONS, PUT, PATCH, POST`, and `DELETE` requests.<br>If you pick the third choice, you may need to restrict access to your Amazon S3 bucket or to your custom origin so users can't perform operations that you don't want them to. For example, you might not want users to have permissions to delete objects from your origin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of HTTP methods that you want CloudFront to forward to your origin. Valid values are 2 (for `GET` and `HEAD` requests), 3 (for `GET`, `HEAD`, and `OPTIONS` requests) and 7 (for `GET, HEAD, OPTIONS, PUT, PATCH, POST`, and `DELETE` requests). |
| `Items` | list<[Method](shapes-2.md#method)> | yes |  | A complex type that contains the HTTP methods that you want CloudFront to process and forward to your origin. |
| `CachedMethods` | [CachedMethods](shapes-2.md#cachedmethods) | no |  |  |

### CachePolicy

- Kind: structure
- A cache policy.<br>When it's attached to a cache behavior, the cache policy determines the following:<br>- The values that CloudFront includes in the cache key. These values can include HTTP headers, cookies, and URL query strings. CloudFront uses the cache key to find an object in its cache that it can return to the viewer.<br>- The default, minimum, and maximum time to live (TTL) values that you want objects to stay in the CloudFront cache.<br>The headers, cookies, and query strings that are included in the cache key are also included in requests that CloudFront sends to the origin. CloudFront sends a request when it can't find a valid object in its cache that matches the request's cache key. If you want to send values to the origin but not include them in the cache key, use `OriginRequestPolicy`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The unique identifier for the cache policy. |
| `LastModifiedTime` | timestamp | yes |  | The date and time when the cache policy was last modified. |
| `CachePolicyConfig` | [CachePolicyConfig](shapes-2.md#cachepolicyconfig) | yes |  | The cache policy configuration. |

### CachePolicyConfig

- Kind: structure
- A cache policy configuration.<br>This configuration determines the following:<br>- The values that CloudFront includes in the cache key. These values can include HTTP headers, cookies, and URL query strings. CloudFront uses the cache key to find an object in its cache that it can return to the viewer.<br>- The default, minimum, and maximum time to live (TTL) values that you want objects to stay in the CloudFront cache.<br>Important:<br>If your minimum TTL is greater than 0, CloudFront will cache content for at least the duration specified in the cache policy's minimum TTL, even if the `Cache-Control: no-cache`, `no-store`, or `private` directives are present in the origin headers.<br>The headers, cookies, and query strings that are included in the cache key are also included in requests that CloudFront sends to the origin. CloudFront sends a request when it can't find a valid object in its cache that matches the request's cache key. If you want to send values to the origin but not include them in the cache key, use `OriginRequestPolicy`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Comment` | string | no |  | A comment to describe the cache policy. The comment cannot be longer than 128 characters. |
| `Name` | string | yes |  | A unique name to identify the cache policy. |
| `DefaultTTL` | long | no |  | The default amount of time, in seconds, that you want objects to stay in the CloudFront cache before CloudFront sends another request to the origin to see if the object has been updated. CloudFront uses this value as the object's time to live (TTL) only when the origin does not send `Cache-Control` or `Expires` headers with the object. For more information, see [Managing How Long Content Stays in an Edge Cache (Expiration)](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Expiration.html) in the Amazon CloudFront Developer Guide.<br>The default value for this field is 86400 seconds (one day). If the value of `MinTTL` is more than 86400 seconds, then the default value for this field is the same as the value of `MinTTL`. |
| `MaxTTL` | long | no |  | The maximum amount of time, in seconds, that objects stay in the CloudFront cache before CloudFront sends another request to the origin to see if the object has been updated. CloudFront uses this value only when the origin sends `Cache-Control` or `Expires` headers with the object. For more information, see [Managing How Long Content Stays in an Edge Cache (Expiration)](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Expiration.html) in the Amazon CloudFront Developer Guide.<br>The default value for this field is 31536000 seconds (one year). If the value of `MinTTL` or `DefaultTTL` is more than 31536000 seconds, then the default value for this field is the same as the value of `DefaultTTL`. |
| `MinTTL` | long | yes |  | The minimum amount of time, in seconds, that you want objects to stay in the CloudFront cache before CloudFront sends another request to the origin to see if the object has been updated. For more information, see [Managing How Long Content Stays in an Edge Cache (Expiration)](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Expiration.html) in the Amazon CloudFront Developer Guide. |
| `ParametersInCacheKeyAndForwardedToOrigin` | [ParametersInCacheKeyAndForwardedToOrigin](shapes-2.md#parametersincachekeyandforwardedtoorigin) | no |  | The HTTP headers, cookies, and URL query strings to include in the cache key. The values included in the cache key are also included in requests that CloudFront sends to the origin. |

### CachePolicyList

- Kind: structure
- A list of cache policies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no |  | If there are more items in the list than are in this response, this element is present. It contains the value that you should use in the `Marker` field of a subsequent request to continue listing cache policies where you left off. |
| `MaxItems` | integer | yes |  | The maximum number of cache policies requested. |
| `Quantity` | integer | yes |  | The total number of cache policies returned in the response. |
| `Items` | list<[CachePolicySummary](shapes-2.md#cachepolicysummary)> | no |  | Contains the cache policies in the list. |

### CachePolicyQueryStringsConfig

- Kind: structure
- An object that determines whether any URL query strings in viewer requests (and if so, which query strings) are included in the cache key and in requests that CloudFront sends to the origin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryStringBehavior` | [CachePolicyQueryStringBehavior](shapes-1.md#cachepolicyquerystringbehavior) | yes |  | Determines whether any URL query strings in viewer requests are included in the cache key and in requests that CloudFront sends to the origin. Valid values are:<br>- `none` – No query strings in viewer requests are included in the cache key or in requests that CloudFront sends to the origin. Even when this field is set to `none`, any query strings that are listed in an `OriginRequestPolicy` are included in origin requests.<br>- `whitelist` – Only the query strings in viewer requests that are listed in the `QueryStringNames` type are included in the cache key and in requests that CloudFront sends to the origin.<br>- `allExcept` – All query strings in viewer requests are included in the cache key and in requests that CloudFront sends to the origin, except those that are listed in the `QueryStringNames` type, which are not included.<br>- `all` – All query strings in viewer requests are included in the cache key and in requests that CloudFront sends to the origin. |
| `QueryStrings` | [QueryStringNames](shapes-2.md#querystringnames) | no |  | Contains the specific query strings in viewer requests that either are or are not included in the cache key and in requests that CloudFront sends to the origin. The behavior depends on whether the `QueryStringBehavior` field in the `CachePolicyQueryStringsConfig` type is set to `whitelist` (the listed query strings are included) or `allExcept` (the listed query strings are not included, but all other query strings are). |

### CachePolicySummary

- Kind: structure
- Contains a cache policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [CachePolicyType](shapes-1.md#cachepolicytype) | yes |  | The type of cache policy, either `managed` (created by Amazon Web Services) or `custom` (created in this Amazon Web Services account). |
| `CachePolicy` | [CachePolicy](shapes-2.md#cachepolicy) | yes |  | The cache policy. |

### CachedMethods

- Kind: structure
- A complex type that controls whether CloudFront caches the response to requests using the specified HTTP methods. There are two choices:<br>- CloudFront caches responses to `GET` and `HEAD` requests.<br>- CloudFront caches responses to `GET`, `HEAD`, and `OPTIONS` requests.<br>If you pick the second choice for your Amazon S3 Origin, you may need to forward Access-Control-Request-Method, Access-Control-Request-Headers, and Origin headers for the responses to be cached correctly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of HTTP methods for which you want CloudFront to cache responses. Valid values are `2` (for caching responses to `GET` and `HEAD` requests) and `3` (for caching responses to `GET`, `HEAD`, and `OPTIONS` requests). |
| `Items` | list<[Method](shapes-2.md#method)> | yes |  | A complex type that contains the HTTP methods that you want CloudFront to cache responses to. Valid values for `CachedMethods` include `GET`, `HEAD`, and `OPTIONS`, depending on which caching option you choose. For more information, see the preceding section. |

### ConnectionFunctionSummary

- Kind: structure
- A connection function summary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]{1,64}$` | The connection function name. |
| `Id` | string | yes | length 1..64 | The connection function ID. |
| `ConnectionFunctionConfig` | [FunctionConfig](shapes-2.md#functionconfig) | yes |  |  |
| `ConnectionFunctionArn` | string | yes |  | The connection function Amazon Resource Name (ARN). |
| `Status` | string | yes |  | The connection function status. |
| `Stage` | [FunctionStage](shapes-1.md#functionstage) | yes |  | The connection function stage. |
| `CreatedTime` | timestamp | yes |  | The connection function created time. |
| `LastModifiedTime` | timestamp | yes |  | The connection function last modified time. |

### ConnectionFunctionTestResult

- Kind: structure
- A connection function test result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionFunctionSummary` | [ConnectionFunctionSummary](shapes-2.md#connectionfunctionsummary) | no |  | The connection function summary. |
| `ComputeUtilization` | string | no |  | The connection function compute utilization. |
| `ConnectionFunctionExecutionLogs` | list<string> | no | sensitive | The connection function execution logs. |
| `ConnectionFunctionErrorMessage` | string | no | sensitive | The connection function error message. |
| `ConnectionFunctionOutput` | string | no | sensitive | The connection function output. |

### CustomHeaders

- Kind: structure
- A complex type that contains the list of Custom Headers for each origin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of custom headers, if any, for this distribution. |
| `Items` | list<[OriginCustomHeader](shapes-2.md#origincustomheader)> | no |  | Optional: A list that contains one `OriginCustomHeader` element for each custom header that you want CloudFront to forward to the origin. If Quantity is `0`, omit `Items`. |

### EndPoint

- Kind: structure
- Contains information about the Amazon Kinesis data stream where you're sending real-time log data in a real-time log configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StreamType` | string | yes |  | The type of data stream where you are sending real-time log data. The only valid value is `Kinesis`. |
| `KinesisStreamConfig` | [KinesisStreamConfig](shapes-2.md#kinesisstreamconfig) | no |  | Contains information about the Amazon Kinesis data stream where you are sending real-time log data in a real-time log configuration. |

### FieldLevelEncryption

- Kind: structure
- A complex data type that includes the profile configurations and other options specified for field-level encryption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The configuration ID for a field-level encryption configuration which includes a set of profiles that specify certain selected data fields to be encrypted by specific public keys. |
| `LastModifiedTime` | timestamp | yes |  | The last time the field-level encryption configuration was changed. |
| `FieldLevelEncryptionConfig` | [FieldLevelEncryptionConfig](shapes-2.md#fieldlevelencryptionconfig) | yes |  | A complex data type that includes the profile configurations specified for field-level encryption. |

### FieldLevelEncryptionConfig

- Kind: structure
- A complex data type that includes the profile configurations specified for field-level encryption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CallerReference` | string | yes |  | A unique number that ensures the request can't be replayed. |
| `Comment` | string | no |  | An optional comment about the configuration. The comment cannot be longer than 128 characters. |
| `QueryArgProfileConfig` | [QueryArgProfileConfig](shapes-2.md#queryargprofileconfig) | no |  | A complex data type that specifies when to forward content if a profile isn't found and the profile that can be provided as a query argument in a request. |
| `ContentTypeProfileConfig` | [ContentTypeProfileConfig](shapes-1.md#contenttypeprofileconfig) | no |  | A complex data type that specifies when to forward content if a content type isn't recognized and profiles to use as by default in a request if a query argument doesn't specify a profile to use. |

### FieldLevelEncryptionList

- Kind: structure
- List of field-level encryption configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no |  | If there are more elements to be listed, this element is present and contains the value that you can use for the `Marker` request parameter to continue listing your configurations where you left off. |
| `MaxItems` | integer | yes |  | The maximum number of elements you want in the response body. |
| `Quantity` | integer | yes |  | The number of field-level encryption items. |
| `Items` | list<[FieldLevelEncryptionSummary](shapes-2.md#fieldlevelencryptionsummary)> | no |  | An array of field-level encryption items. |

### FieldLevelEncryptionSummary

- Kind: structure
- A summary of a field-level encryption item.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The unique ID of a field-level encryption item. |
| `LastModifiedTime` | timestamp | yes |  | The last time that the summary of field-level encryption items was modified. |
| `Comment` | string | no |  | An optional comment about the field-level encryption item. The comment cannot be longer than 128 characters. |
| `QueryArgProfileConfig` | [QueryArgProfileConfig](shapes-2.md#queryargprofileconfig) | no |  | A summary of a query argument-profile mapping. |
| `ContentTypeProfileConfig` | [ContentTypeProfileConfig](shapes-1.md#contenttypeprofileconfig) | no |  | A summary of a content type-profile mapping. |

### ForwardedValues

- Kind: structure
- Note:<br>This field only supports standard distributions. You can't specify this field for multi-tenant distributions. For more information, see [Unsupported features for SaaS Manager for Amazon CloudFront](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-config-options.html#unsupported-saas) in the Amazon CloudFront Developer Guide.<br>This field is deprecated. We recommend that you use a cache policy or an origin request policy instead of this field.<br>If you want to include values in the cache key, use a cache policy. For more information, see [Creating cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html#cache-key-create-cache-policy) in the Amazon CloudFront Developer Guide.<br>If you want to send values to the origin but not include them in the cache key, use an origin request policy. For more information, see [Creating origin request policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-origin-requests.html#origin-request-create-origin-request-policy) in the Amazon CloudFront Developer Guide.<br>A complex type that specifies how CloudFront handles query strings, cookies, and HTTP headers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryString` | boolean | yes |  | This field is deprecated. We recommend that you use a cache policy or an origin request policy instead of this field.<br>If you want to include query strings in the cache key, use a cache policy. For more information, see [Creating cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html#cache-key-create-cache-policy) in the Amazon CloudFront Developer Guide.<br>If you want to send query strings to the origin but not include them in the cache key, use an origin request policy. For more information, see [Creating origin request policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-origin-requests.html#origin-request-create-origin-request-policy) in the Amazon CloudFront Developer Guide.<br>Indicates whether you want CloudFront to forward query strings to the origin that is associated with this cache behavior and cache based on the query string parameters. CloudFront behavior depends on the value of `QueryString` and on the values that you specify for `QueryStringCacheKeys`, if any:<br>If you specify true for `QueryString` and you don't specify any values for `QueryStringCacheKeys`, CloudFront forwards all query string parameters to the origin and caches based on all query string parameters. Depending on how many query string parameters and values you have, this can adversely affect performance because CloudFront must forward more requests to the origin.<br>If you specify true for `QueryString` and you specify one or more values for `QueryStringCacheKeys`, CloudFront forwards all query string parameters to the origin, but it only caches based on the query string parameters that you specify.<br>If you specify false for `QueryString`, CloudFront doesn't forward any query string parameters to the origin, and doesn't cache based on query string parameters.<br>For more information, see [Configuring CloudFront to Cache Based on Query String Parameters](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/QueryStringParameters.html) in the Amazon CloudFront Developer Guide. |
| `Cookies` | [CookiePreference](shapes-1.md#cookiepreference) | yes |  | This field is deprecated. We recommend that you use a cache policy or an origin request policy instead of this field.<br>If you want to include cookies in the cache key, use a cache policy. For more information, see [Creating cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html#cache-key-create-cache-policy) in the Amazon CloudFront Developer Guide.<br>If you want to send cookies to the origin but not include them in the cache key, use an origin request policy. For more information, see [Creating origin request policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-origin-requests.html#origin-request-create-origin-request-policy) in the Amazon CloudFront Developer Guide.<br>A complex type that specifies whether you want CloudFront to forward cookies to the origin and, if so, which ones. For more information about forwarding cookies to the origin, see [How CloudFront Forwards, Caches, and Logs Cookies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Cookies.html) in the Amazon CloudFront Developer Guide. |
| `Headers` | [Headers](shapes-1.md#headers) | no |  | This field is deprecated. We recommend that you use a cache policy or an origin request policy instead of this field.<br>If you want to include headers in the cache key, use a cache policy. For more information, see [Creating cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html#cache-key-create-cache-policy) in the Amazon CloudFront Developer Guide.<br>If you want to send headers to the origin but not include them in the cache key, use an origin request policy. For more information, see [Creating origin request policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-origin-requests.html#origin-request-create-origin-request-policy) in the Amazon CloudFront Developer Guide.<br>A complex type that specifies the `Headers`, if any, that you want CloudFront to forward to the origin for this cache behavior (whitelisted headers). For the headers that you specify, CloudFront also caches separate versions of a specified object that is based on the header values in viewer requests.<br>For more information, see [Caching Content Based on Request Headers](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/header-caching.html) in the Amazon CloudFront Developer Guide. |
| `QueryStringCacheKeys` | [QueryStringCacheKeys](shapes-2.md#querystringcachekeys) | no |  | This field is deprecated. We recommend that you use a cache policy or an origin request policy instead of this field.<br>If you want to include query strings in the cache key, use a cache policy. For more information, see [Creating cache policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html#cache-key-create-cache-policy) in the Amazon CloudFront Developer Guide.<br>If you want to send query strings to the origin but not include them in the cache key, use an origin request policy. For more information, see [Creating origin request policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-origin-requests.html#origin-request-create-origin-request-policy) in the Amazon CloudFront Developer Guide.<br>A complex type that contains information about the query string parameters that you want CloudFront to use for caching for this cache behavior. |

### FunctionConfig

- Kind: structure
- Contains configuration information about a CloudFront function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Comment` | string | yes |  | A comment to describe the function. The comment cannot be longer than 128 characters. |
| `Runtime` | [FunctionRuntime](shapes-1.md#functionruntime) | yes |  | The function's runtime environment version. |
| `KeyValueStoreAssociations` | [KeyValueStoreAssociations](shapes-2.md#keyvaluestoreassociations) | no |  | The configuration for the key value store associations. |

### FunctionList

- Kind: structure
- A list of CloudFront functions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no |  | If there are more items in the list than are in this response, this element is present. It contains the value that you should use in the `Marker` field of a subsequent request to continue listing functions where you left off. |
| `MaxItems` | integer | yes |  | The maximum number of functions requested. |
| `Quantity` | integer | yes |  | The number of functions returned in the response. |
| `Items` | list<[FunctionSummary](shapes-2.md#functionsummary)> | no |  | Contains the functions in the list. |

### FunctionSummary

- Kind: structure
- Contains configuration information and metadata about a CloudFront function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `^[a-zA-Z0-9-_]{1,64}$` | The name of the CloudFront function. |
| `Status` | string | no |  | The status of the CloudFront function. |
| `FunctionConfig` | [FunctionConfig](shapes-2.md#functionconfig) | yes |  | Contains configuration information about a CloudFront function. |
| `FunctionMetadata` | [FunctionMetadata](shapes-1.md#functionmetadata) | yes |  | Contains metadata about a CloudFront function. |

### Invalidation

- Kind: structure
- An invalidation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The identifier for the invalidation request. For example: `IDFDVBD632BHDS5`. |
| `Status` | string | yes |  | The status of the invalidation request. When the invalidation batch is finished, the status is `Completed`. |
| `CreateTime` | timestamp | yes |  | The date and time the invalidation request was first made. |
| `InvalidationBatch` | [InvalidationBatch](shapes-2.md#invalidationbatch) | yes |  | The current invalidation information for the batch request. |

### InvalidationBatch

- Kind: structure
- An invalidation batch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Paths` | [Paths](shapes-2.md#paths) | yes |  | A complex type that contains information about the objects that you want to invalidate using paths and tags. For more information, see [Specifying the Objects to Invalidate](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Invalidation.html#invalidation-specifying-objects) in the Amazon CloudFront Developer Guide. |
| `CallerReference` | string | yes |  | A value that you specify to uniquely identify an invalidation request. CloudFront uses the value to prevent you from accidentally resubmitting an identical request. Whenever you create a new invalidation request, you must specify a new value for `CallerReference` and change other values in the request as applicable. One way to ensure that the value of `CallerReference` is unique is to use a `timestamp`, for example, `20120301090000`.<br>If you make a second invalidation request with the same value for `CallerReference`, and if the rest of the request is the same, CloudFront doesn't create a new invalidation request. Instead, CloudFront returns information about the invalidation request that you previously created with the same `CallerReference`.<br>If `CallerReference` is a value you already sent in a previous invalidation batch request but the content of any `Path` is different from the original request, CloudFront returns an `InvalidationBatchAlreadyExists` error. |

### KeyValueStore

- Kind: structure
- The key value store. Use this to separate data from function code, allowing you to update data without having to publish a new version of a function. The key value store holds keys and their corresponding values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the key value store. |
| `Id` | string | yes |  | The unique Id for the key value store. |
| `Comment` | string | yes |  | A comment for the key value store. |
| `ARN` | string | yes |  | The Amazon Resource Name (ARN) of the key value store. |
| `Status` | string | no |  | The status of the key value store. |
| `LastModifiedTime` | timestamp | yes |  | The last-modified time of the key value store. |

### KeyValueStoreAssociation

- Kind: structure
- The key value store association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyValueStoreARN` | string | yes | length 0..90; pattern `^arn:aws(-[a-z]+)*:cloudfront::[0-9]{12}:key-value-store\/[0-9a-fA-F-]{36}$` | The Amazon Resource Name (ARN) of the key value store association. |

### KeyValueStoreAssociations

- Kind: structure
- The key value store associations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The quantity of key value store associations. |
| `Items` | list<[KeyValueStoreAssociation](shapes-2.md#keyvaluestoreassociation)> | no |  | The items of the key value store association. |

### KeyValueStoreList

- Kind: structure
- The key value store list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no |  | The next marker associated with the key value store list. |
| `MaxItems` | integer | yes |  | The maximum number of items in the key value store list. |
| `Quantity` | integer | yes |  | The quantity of the key value store list. |
| `Items` | list<[KeyValueStore](shapes-2.md#keyvaluestore)> | no |  | The items of the key value store list. |

### KinesisStreamConfig

- Kind: structure
- Contains information about the Amazon Kinesis data stream where you are sending real-time log data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleARN` | string | yes |  | The Amazon Resource Name (ARN) of an Identity and Access Management (IAM) role that CloudFront can use to send real-time log data to your Kinesis data stream.<br>For more information the IAM role, see [Real-time log configuration IAM role](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/real-time-logs.html#understand-real-time-log-config-iam-role) in the Amazon CloudFront Developer Guide. |
| `StreamARN` | string | yes |  | The Amazon Resource Name (ARN) of the Kinesis data stream where you are sending real-time log data. |

### LambdaFunctionAssociation

- Kind: structure
- A complex type that contains a Lambda@Edge function association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LambdaFunctionARN` | string | yes |  | The ARN of the Lambda@Edge function. You must specify the ARN of a function version; you can't specify an alias or $LATEST. |
| `EventType` | [EventType](shapes-1.md#eventtype) | yes |  | Specifies the event type that triggers a Lambda@Edge function invocation. You can specify the following values:<br>- `viewer-request`: The function executes when CloudFront receives a request from a viewer and before it checks to see whether the requested object is in the edge cache.<br>- `origin-request`: The function executes only when CloudFront sends a request to your origin. When the requested object is in the edge cache, the function doesn't execute.<br>- `origin-response`: The function executes after CloudFront receives a response from the origin and before it caches the object in the response. When the requested object is in the edge cache, the function doesn't execute.<br>- `viewer-response`: The function executes before CloudFront returns the requested object to the viewer. The function executes regardless of whether the object was already in the edge cache.<br>If the origin returns an HTTP status code other than HTTP 200 (OK), the function doesn't execute. |
| `IncludeBody` | boolean | no |  | A flag that allows a Lambda@Edge function to have read access to the body content. For more information, see [Accessing the Request Body by Choosing the Include Body Option](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/lambda-include-body-access.html) in the Amazon CloudFront Developer Guide. |

### LambdaFunctionAssociations

- Kind: structure
- A complex type that specifies a list of Lambda@Edge functions associations for a cache behavior.<br>If you want to invoke one or more Lambda@Edge functions triggered by requests that match the `PathPattern` of the cache behavior, specify the applicable values for `Quantity` and `Items`. Note that there can be up to 4 `LambdaFunctionAssociation` items in this list (one for each possible value of `EventType`) and each `EventType` can be associated with only one function.<br>If you don't want to invoke any Lambda@Edge functions for the requests that match `PathPattern`, specify `0` for `Quantity` and omit `Items`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of Lambda@Edge function associations for this cache behavior. |
| `Items` | list<[LambdaFunctionAssociation](shapes-2.md#lambdafunctionassociation)> | no |  | Optional: A complex type that contains `LambdaFunctionAssociation` items for this cache behavior. If `Quantity` is `0`, you can omit `Items`. |

### LoggingConfig

- Kind: structure
- A complex type that specifies whether access logs are written for the distribution.<br>Note:<br>If you already enabled standard logging (legacy) and you want to enable standard logging (v2) to send your access logs to Amazon S3, we recommend that you specify a different Amazon S3 bucket or use a separate path in the same bucket (for example, use a log prefix or partitioning). This helps you keep track of which log files are associated with which logging subscription and prevents log files from overwriting each other. For more information, see [Standard logging (access logs)](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/AccessLogs.html) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no | model default `false` | Specifies whether you want CloudFront to save access logs to an Amazon S3 bucket. If you don't want to enable logging when you create a distribution or if you want to disable logging for an existing distribution, specify `false` for `Enabled`, and specify empty `Bucket` and `Prefix` elements. If you specify `false` for `Enabled` but you specify values for `Bucket` and `prefix`, the values are automatically deleted. |
| `IncludeCookies` | boolean | no | model default `false` | Specifies whether you want CloudFront to include cookies in access logs, specify `true` for `IncludeCookies`. If you choose to include cookies in logs, CloudFront logs all cookies regardless of how you configure the cache behaviors for this distribution. If you don't want to include cookies when you create a distribution or if you want to disable include cookies for an existing distribution, specify `false` for `IncludeCookies`. |
| `Bucket` | string | no | model default `""` | The Amazon S3 bucket to store the access logs in, for example, `amzn-s3-demo-bucket.s3.amazonaws.com`. |
| `Prefix` | string | no | model default `""` | An optional string that you want CloudFront to prefix to the access log `filenames` for this distribution, for example, `myprefix/`. If you want to enable logging, but you don't want to specify a prefix, you still must include an empty `Prefix` element in the `Logging` element. |

### ManagedCertificateStatus

- Kind: enum

| Value | Description |
|---|---|
| `pending-validation` |  |
| `issued` |  |
| `inactive` |  |
| `expired` |  |
| `validation-timed-out` |  |
| `revoked` |  |
| `failed` |  |

### Method

- Kind: enum

| Value | Description |
|---|---|
| `GET` |  |
| `HEAD` |  |
| `POST` |  |
| `PUT` |  |
| `PATCH` |  |
| `OPTIONS` |  |
| `DELETE` |  |

### MinimumProtocolVersion

- Kind: enum

| Value | Description |
|---|---|
| `SSLv3` |  |
| `TLSv1` |  |
| `TLSv1_2016` |  |
| `TLSv1.1_2016` |  |
| `TLSv1.2_2018` |  |
| `TLSv1.2_2019` |  |
| `TLSv1.2_2021` |  |
| `TLSv1.3_2025` |  |
| `TLSv1.2_2025` |  |

### MissingBody

- Kind: structure (error, client, HTTP 400)
- This operation requires a body. Ensure that the body is present and the `Content-Type` header is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### MonitoringSubscription

- Kind: structure
- A monitoring subscription. This structure contains information about whether additional CloudWatch metrics are enabled for a given CloudFront distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RealtimeMetricsSubscriptionConfig` | [RealtimeMetricsSubscriptionConfig](shapes-2.md#realtimemetricssubscriptionconfig) | no |  | A subscription configuration for additional CloudWatch metrics. |

### MonitoringSubscriptionAlreadyExists

- Kind: structure (error, client, HTTP 409)
- A monitoring subscription already exists for the specified distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NoSuchCachePolicy

- Kind: structure (error, client, HTTP 404)
- The cache policy does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NoSuchCloudFrontOriginAccessIdentity

- Kind: structure (error, client, HTTP 404)
- The specified origin access identity does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NoSuchContinuousDeploymentPolicy

- Kind: structure (error, client, HTTP 404)
- The continuous deployment policy doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NoSuchDistribution

- Kind: structure (error, client, HTTP 404)
- The specified distribution does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NoSuchFieldLevelEncryptionConfig

- Kind: structure (error, client, HTTP 404)
- The specified configuration for field-level encryption doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NoSuchFieldLevelEncryptionProfile

- Kind: structure (error, client, HTTP 404)
- The specified profile for field-level encryption doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NoSuchFunctionExists

- Kind: structure (error, client, HTTP 404)
- The function does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NoSuchInvalidation

- Kind: structure (error, client, HTTP 404)
- The specified invalidation does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NoSuchMonitoringSubscription

- Kind: structure (error, client, HTTP 404)
- A monitoring subscription does not exist for the specified distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NoSuchOrigin

- Kind: structure (error, client, HTTP 404)
- No origin exists with the specified `Origin Id`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NoSuchOriginAccessControl

- Kind: structure (error, client, HTTP 404)
- The origin access control does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NoSuchOriginRequestPolicy

- Kind: structure (error, client, HTTP 404)
- The origin request policy does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NoSuchPublicKey

- Kind: structure (error, client, HTTP 404)
- The specified public key doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NoSuchRealtimeLogConfig

- Kind: structure (error, client, HTTP 404)
- The real-time log configuration does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NoSuchResource

- Kind: structure (error, client, HTTP 404)
- A resource that was specified is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NoSuchResponseHeadersPolicy

- Kind: structure (error, client, HTTP 404)
- The response headers policy does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NoSuchStreamingDistribution

- Kind: structure (error, client, HTTP 404)
- The specified streaming distribution does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### OnDomainTakeover

- Kind: enum

| Value | Description |
|---|---|
| `allow` |  |
| `reject` |  |

### OriginAccessControl

- Kind: structure
- A CloudFront origin access control, including its unique identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The unique identifier of the origin access control. |
| `OriginAccessControlConfig` | [OriginAccessControlConfig](shapes-2.md#originaccesscontrolconfig) | no |  | The origin access control. |

### OriginAccessControlAlreadyExists

- Kind: structure (error, client, HTTP 409)
- An origin access control with the specified parameters already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### OriginAccessControlConfig

- Kind: structure
- A CloudFront origin access control configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | A name to identify the origin access control. You can specify up to 64 characters. |
| `Description` | string | no |  | A description of the origin access control. |
| `SigningProtocol` | [OriginAccessControlSigningProtocols](shapes-2.md#originaccesscontrolsigningprotocols) | yes |  | The signing protocol of the origin access control, which determines how CloudFront signs (authenticates) requests. The only valid values are `sigv4` and `sigv4a`. |
| `SigningBehavior` | [OriginAccessControlSigningBehaviors](shapes-2.md#originaccesscontrolsigningbehaviors) | yes |  | Specifies which requests CloudFront signs (adds authentication information to). Specify `always` for the most common use case. For more information, see [origin access control advanced settings](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html#oac-advanced-settings) in the Amazon CloudFront Developer Guide.<br>This field can have one of the following values:<br>- `always` – CloudFront signs all origin requests, overwriting the `Authorization` header from the viewer request if one exists.<br>- `never` – CloudFront doesn't sign any origin requests. This value turns off origin access control for all origins in all distributions that use this origin access control.<br>- `no-override` – If the viewer request doesn't contain the `Authorization` header, then CloudFront signs the origin request. If the viewer request contains the `Authorization` header, then CloudFront doesn't sign the origin request and instead passes along the `Authorization` header from the viewer request. WARNING: To pass along the `Authorization` header from the viewer request, you must add the `Authorization` header to a [cache policy](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html) for all cache behaviors that use origins associated with this origin access control.<br>- `always-amz-auth` – CloudFront signs all origin requests with Amazon authentication headers. If the viewer request contains the `Authorization` header, then CloudFront also forwards that header to the origin. This value is only valid with Lambda-Web origins. WARNING: To forward the `Authorization` header from the viewer request, you must add the `Authorization` header to a [cache policy](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html) for all cache behaviors that use origins associated with this origin access control. |
| `OriginAccessControlOriginType` | [OriginAccessControlOriginTypes](shapes-2.md#originaccesscontrolorigintypes) | yes |  | The type of origin that this origin access control is for. |

### OriginAccessControlInUse

- Kind: structure (error, client, HTTP 409)
- Cannot delete the origin access control because it's in use by one or more distributions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### OriginAccessControlList

- Kind: structure
- A list of CloudFront origin access controls.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Marker` | string | yes |  | The value of the `Marker` field that was provided in the request. |
| `NextMarker` | string | no |  | If there are more items in the list than are in this response, this element is present. It contains the value to use in the `Marker` field of another request to continue listing origin access controls. |
| `MaxItems` | integer | yes |  | The maximum number of origin access controls requested. |
| `IsTruncated` | boolean | yes |  | If there are more items in the list than are in this response, this value is `true`. |
| `Quantity` | integer | yes |  | The number of origin access controls returned in the response. |
| `Items` | list<[OriginAccessControlSummary](shapes-2.md#originaccesscontrolsummary)> | no |  | Contains the origin access controls in the list. |

### OriginAccessControlOriginTypes

- Kind: enum

| Value | Description |
|---|---|
| `s3` |  |
| `mediastore` |  |
| `mediapackagev2` |  |
| `lambda` |  |

### OriginAccessControlSigningBehaviors

- Kind: enum

| Value | Description |
|---|---|
| `never` |  |
| `always` |  |
| `no-override` |  |
| `always-amz-auth` |  |

### OriginAccessControlSigningProtocols

- Kind: enum

| Value | Description |
|---|---|
| `sigv4` |  |
| `sigv4a` |  |

### OriginAccessControlSummary

- Kind: structure
- A CloudFront origin access control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The unique identifier of the origin access control. |
| `Description` | string | yes |  | A description of the origin access control. |
| `Name` | string | yes |  | A unique name that identifies the origin access control. |
| `SigningProtocol` | [OriginAccessControlSigningProtocols](shapes-2.md#originaccesscontrolsigningprotocols) | yes |  | The signing protocol of the origin access control. The signing protocol determines how CloudFront signs (authenticates) requests. The only valid values are `sigv4` and `sigv4a`. |
| `SigningBehavior` | [OriginAccessControlSigningBehaviors](shapes-2.md#originaccesscontrolsigningbehaviors) | yes |  | A value that specifies which requests CloudFront signs (adds authentication information to). This field can have one of the following values:<br>- `never` – CloudFront doesn't sign any origin requests.<br>- `always` – CloudFront signs all origin requests, overwriting the `Authorization` header from the viewer request if necessary.<br>- `no-override` – If the viewer request doesn't contain the `Authorization` header, CloudFront signs the origin request. If the viewer request contains the `Authorization` header, CloudFront doesn't sign the origin request, but instead passes along the `Authorization` header that it received in the viewer request.<br>- `always-amz-auth` – CloudFront signs all origin requests with Amazon authentication headers, and forwards the viewer's `Authorization` header to the origin if one is present. This value is only valid with Lambda-Web origins. |
| `OriginAccessControlOriginType` | [OriginAccessControlOriginTypes](shapes-2.md#originaccesscontrolorigintypes) | yes |  | The type of origin that this origin access control is for. |

### OriginCustomHeader

- Kind: structure
- A complex type that contains `HeaderName` and `HeaderValue` elements, if any, for this distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HeaderName` | string | yes |  | The name of a header that you want CloudFront to send to your origin. For more information, see [Adding Custom Headers to Origin Requests](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/forward-custom-headers.html) in the Amazon CloudFront Developer Guide. |
| `HeaderValue` | string | yes | sensitive | The value for the header that you specified in the `HeaderName` field. |

### OriginGroupMember

- Kind: structure
- An origin in an origin group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OriginId` | string | yes |  | The ID for an origin in an origin group. |

### OriginGroupMembers

- Kind: structure
- A complex data type for the origins included in an origin group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of origins in an origin group. |
| `Items` | list<[OriginGroupMember](shapes-2.md#origingroupmember)> | yes | length 2..2 | Items (origins) in an origin group. |

### OriginGroupSelectionCriteria

- Kind: enum

| Value | Description |
|---|---|
| `default` |  |
| `media-quality-based` |  |

### OriginHttpVersion

- Kind: enum
- HTTP version CloudFront uses for connections to a custom or VPC origin. http2 negotiates HTTP/2 via ALPN, with automatic fallback to HTTP/1.1 if the origin does not support HTTP/2. CloudFront uses HTTP/2 only over TLS 1.2 or later; otherwise it uses HTTP/1.1. When absent, HTTP/1.1 is used.

| Value | Description |
|---|---|
| `http1.1` |  |
| `http2` |  |

### OriginMtlsConfig

- Kind: structure
- Configures mutual TLS authentication between CloudFront and your origin server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientCertificateArn` | string | yes |  | The Amazon Resource Name (ARN) of the client certificate stored in Amazon Web Services Certificate Manager (ACM) that CloudFront uses to authenticate with your origin using Mutual TLS. |

### OriginProtocolPolicy

- Kind: enum

| Value | Description |
|---|---|
| `http-only` |  |
| `match-viewer` |  |
| `https-only` |  |

### OriginRequestPolicy

- Kind: structure
- An origin request policy.<br>When it's attached to a cache behavior, the origin request policy determines the values that CloudFront includes in requests that it sends to the origin. Each request that CloudFront sends to the origin includes the following:<br>- The request body and the URL path (without the domain name) from the viewer request.<br>- The headers that CloudFront automatically includes in every origin request, including `Host`, `User-Agent`, and `X-Amz-Cf-Id`.<br>- All HTTP headers, cookies, and URL query strings that are specified in the cache policy or the origin request policy. These can include items from the viewer request and, in the case of headers, additional ones that are added by CloudFront.<br>CloudFront sends a request when it can't find an object in its cache that matches the request. If you want to send values to the origin and also include them in the cache key, use `CachePolicy`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The unique identifier for the origin request policy. |
| `LastModifiedTime` | timestamp | yes |  | The date and time when the origin request policy was last modified. |
| `OriginRequestPolicyConfig` | [OriginRequestPolicyConfig](shapes-2.md#originrequestpolicyconfig) | yes |  | The origin request policy configuration. |

### OriginRequestPolicyAlreadyExists

- Kind: structure (error, client, HTTP 409)
- An origin request policy with this name already exists. You must provide a unique name. To modify an existing origin request policy, use `UpdateOriginRequestPolicy`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### OriginRequestPolicyConfig

- Kind: structure
- An origin request policy configuration.<br>This configuration determines the values that CloudFront includes in requests that it sends to the origin. Each request that CloudFront sends to the origin includes the following:<br>- The request body and the URL path (without the domain name) from the viewer request.<br>- The headers that CloudFront automatically includes in every origin request, including `Host`, `User-Agent`, and `X-Amz-Cf-Id`.<br>- All HTTP headers, cookies, and URL query strings that are specified in the cache policy or the origin request policy. These can include items from the viewer request and, in the case of headers, additional ones that are added by CloudFront.<br>CloudFront sends a request when it can't find an object in its cache that matches the request. If you want to send values to the origin and also include them in the cache key, use `CachePolicy`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Comment` | string | no |  | A comment to describe the origin request policy. The comment cannot be longer than 128 characters. |
| `Name` | string | yes |  | A unique name to identify the origin request policy. |
| `HeadersConfig` | [OriginRequestPolicyHeadersConfig](shapes-2.md#originrequestpolicyheadersconfig) | yes |  | The HTTP headers to include in origin requests. These can include headers from viewer requests and additional headers added by CloudFront. |
| `CookiesConfig` | [OriginRequestPolicyCookiesConfig](shapes-2.md#originrequestpolicycookiesconfig) | yes |  | The cookies from viewer requests to include in origin requests. |
| `QueryStringsConfig` | [OriginRequestPolicyQueryStringsConfig](shapes-2.md#originrequestpolicyquerystringsconfig) | yes |  | The URL query strings from viewer requests to include in origin requests. |

### OriginRequestPolicyCookieBehavior

- Kind: enum

| Value | Description |
|---|---|
| `none` |  |
| `whitelist` |  |
| `all` |  |
| `allExcept` |  |

### OriginRequestPolicyCookiesConfig

- Kind: structure
- An object that determines whether any cookies in viewer requests (and if so, which cookies) are included in requests that CloudFront sends to the origin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CookieBehavior` | [OriginRequestPolicyCookieBehavior](shapes-2.md#originrequestpolicycookiebehavior) | yes |  | Determines whether cookies in viewer requests are included in requests that CloudFront sends to the origin. Valid values are:<br>- `none` – No cookies in viewer requests are included in requests that CloudFront sends to the origin. Even when this field is set to `none`, any cookies that are listed in a `CachePolicy` are included in origin requests.<br>- `whitelist` – Only the cookies in viewer requests that are listed in the `CookieNames` type are included in requests that CloudFront sends to the origin.<br>- `all` – All cookies in viewer requests are included in requests that CloudFront sends to the origin.<br>- `allExcept` – All cookies in viewer requests are included in requests that CloudFront sends to the origin, except for those listed in the `CookieNames` type, which are not included. |
| `Cookies` | [CookieNames](shapes-1.md#cookienames) | no |  |  |

### OriginRequestPolicyHeaderBehavior

- Kind: enum

| Value | Description |
|---|---|
| `none` |  |
| `whitelist` |  |
| `allViewer` |  |
| `allViewerAndWhitelistCloudFront` |  |
| `allExcept` |  |

### OriginRequestPolicyHeadersConfig

- Kind: structure
- An object that determines whether any HTTP headers (and if so, which headers) are included in requests that CloudFront sends to the origin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HeaderBehavior` | [OriginRequestPolicyHeaderBehavior](shapes-2.md#originrequestpolicyheaderbehavior) | yes |  | Determines whether any HTTP headers are included in requests that CloudFront sends to the origin. Valid values are:<br>- `none` – No HTTP headers in viewer requests are included in requests that CloudFront sends to the origin. Even when this field is set to `none`, any headers that are listed in a `CachePolicy` are included in origin requests.<br>- `whitelist` – Only the HTTP headers that are listed in the `Headers` type are included in requests that CloudFront sends to the origin.<br>- `allViewer` – All HTTP headers in viewer requests are included in requests that CloudFront sends to the origin.<br>- `allViewerAndWhitelistCloudFront` – All HTTP headers in viewer requests and the additional CloudFront headers that are listed in the `Headers` type are included in requests that CloudFront sends to the origin. The additional headers are added by CloudFront.<br>- `allExcept` – All HTTP headers in viewer requests are included in requests that CloudFront sends to the origin, except for those listed in the `Headers` type, which are not included. |
| `Headers` | [Headers](shapes-1.md#headers) | no |  |  |

### OriginRequestPolicyInUse

- Kind: structure (error, client, HTTP 409)
- Cannot delete the origin request policy because it is attached to one or more cache behaviors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### OriginRequestPolicyList

- Kind: structure
- A list of origin request policies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no |  | If there are more items in the list than are in this response, this element is present. It contains the value that you should use in the `Marker` field of a subsequent request to continue listing origin request policies where you left off. |
| `MaxItems` | integer | yes |  | The maximum number of origin request policies requested. |
| `Quantity` | integer | yes |  | The total number of origin request policies returned in the response. |
| `Items` | list<[OriginRequestPolicySummary](shapes-2.md#originrequestpolicysummary)> | no |  | Contains the origin request policies in the list. |

### OriginRequestPolicyQueryStringBehavior

- Kind: enum

| Value | Description |
|---|---|
| `none` |  |
| `whitelist` |  |
| `all` |  |
| `allExcept` |  |

### OriginRequestPolicyQueryStringsConfig

- Kind: structure
- An object that determines whether any URL query strings in viewer requests (and if so, which query strings) are included in requests that CloudFront sends to the origin.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryStringBehavior` | [OriginRequestPolicyQueryStringBehavior](shapes-2.md#originrequestpolicyquerystringbehavior) | yes |  | Determines whether any URL query strings in viewer requests are included in requests that CloudFront sends to the origin. Valid values are:<br>- `none` – No query strings in viewer requests are included in requests that CloudFront sends to the origin. Even when this field is set to `none`, any query strings that are listed in a `CachePolicy` are included in origin requests.<br>- `whitelist` – Only the query strings in viewer requests that are listed in the `QueryStringNames` type are included in requests that CloudFront sends to the origin.<br>- `all` – All query strings in viewer requests are included in requests that CloudFront sends to the origin.<br>- `allExcept` – All query strings in viewer requests are included in requests that CloudFront sends to the origin, except for those listed in the `QueryStringNames` type, which are not included. |
| `QueryStrings` | [QueryStringNames](shapes-2.md#querystringnames) | no |  | Contains the specific query strings in viewer requests that either are or are not included in requests that CloudFront sends to the origin. The behavior depends on whether the `QueryStringBehavior` field in the `OriginRequestPolicyQueryStringsConfig` type is set to `whitelist` (the listed query strings are included) or `allExcept` (the listed query strings are not included, but all other query strings are). |

### OriginRequestPolicySummary

- Kind: structure
- Contains an origin request policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [OriginRequestPolicyType](shapes-2.md#originrequestpolicytype) | yes |  | The type of origin request policy, either `managed` (created by Amazon Web Services) or `custom` (created in this Amazon Web Services account). |
| `OriginRequestPolicy` | [OriginRequestPolicy](shapes-2.md#originrequestpolicy) | yes |  | The origin request policy. |

### OriginRequestPolicyType

- Kind: enum

| Value | Description |
|---|---|
| `managed` |  |
| `custom` |  |

### OriginShield

- Kind: structure
- CloudFront Origin Shield.<br>Using Origin Shield can help reduce the load on your origin. For more information, see [Using Origin Shield](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/origin-shield.html) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | A flag that specifies whether Origin Shield is enabled.<br>When it's enabled, CloudFront routes all requests through Origin Shield, which can help protect your origin. When it's disabled, CloudFront might send requests directly to your origin from multiple edge locations or regional edge caches. |
| `OriginShieldRegion` | string | no | length 1..32; pattern `^([a-z]+-){2,3}\d+$` | The Amazon Web Services Region for Origin Shield.<br>Specify the Amazon Web Services Region that has the lowest latency to your origin. To specify a region, use the region code, not the region name. For example, specify the US East (Ohio) region as `us-east-2`.<br>When you enable CloudFront Origin Shield, you must specify the Amazon Web Services Region for Origin Shield. For the list of Amazon Web Services Regions that you can specify, and for help choosing the best Region for your origin, see [Choosing the Amazon Web Services Region for Origin Shield](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/origin-shield.html#choose-origin-shield-region) in the Amazon CloudFront Developer Guide. |

### Parameter

- Kind: structure
- A list of parameter values to add to the resource. A parameter is specified as a key-value pair. A valid parameter value must exist for any parameter that is marked as required in the multi-tenant distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-_]+$` | The parameter name. |
| `Value` | string | yes | length 1..256 | The parameter value. |

### ParametersInCacheKeyAndForwardedToOrigin

- Kind: structure
- This object determines the values that CloudFront includes in the cache key. These values can include HTTP headers, cookies, and URL query strings. CloudFront uses the cache key to find an object in its cache that it can return to the viewer.<br>The headers, cookies, and query strings that are included in the cache key are also included in requests that CloudFront sends to the origin. CloudFront sends a request when it can't find an object in its cache that matches the request's cache key. If you want to send values to the origin but not include them in the cache key, use `OriginRequestPolicy`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableAcceptEncodingGzip` | boolean | yes |  | A flag that can affect whether the `Accept-Encoding` HTTP header is included in the cache key and included in requests that CloudFront sends to the origin.<br>This field is related to the `EnableAcceptEncodingBrotli` field. If one or both of these fields is `true` and the viewer request includes the `Accept-Encoding` header, then CloudFront does the following:<br>- Normalizes the value of the viewer's `Accept-Encoding` header<br>- Includes the normalized header in the cache key<br>- Includes the normalized header in the request to the origin, if a request is necessary<br>For more information, see [Compression support](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html#cache-policy-compressed-objects) in the Amazon CloudFront Developer Guide.<br>If you set this value to `true`, and this cache behavior also has an origin request policy attached, do not include the `Accept-Encoding` header in the origin request policy. CloudFront always includes the `Accept-Encoding` header in origin requests when the value of this field is `true`, so including this header in an origin request policy has no effect.<br>If both of these fields are `false`, then CloudFront treats the `Accept-Encoding` header the same as any other HTTP header in the viewer request. By default, it's not included in the cache key and it's not included in origin requests. In this case, you can manually add `Accept-Encoding` to the headers whitelist like any other HTTP header. |
| `EnableAcceptEncodingBrotli` | boolean | no |  | A flag that can affect whether the `Accept-Encoding` HTTP header is included in the cache key and included in requests that CloudFront sends to the origin.<br>This field is related to the `EnableAcceptEncodingGzip` field. If one or both of these fields is `true` and the viewer request includes the `Accept-Encoding` header, then CloudFront does the following:<br>- Normalizes the value of the viewer's `Accept-Encoding` header<br>- Includes the normalized header in the cache key<br>- Includes the normalized header in the request to the origin, if a request is necessary<br>For more information, see [Compression support](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-the-cache-key.html#cache-policy-compressed-objects) in the Amazon CloudFront Developer Guide.<br>If you set this value to `true`, and this cache behavior also has an origin request policy attached, do not include the `Accept-Encoding` header in the origin request policy. CloudFront always includes the `Accept-Encoding` header in origin requests when the value of this field is `true`, so including this header in an origin request policy has no effect.<br>If both of these fields are `false`, then CloudFront treats the `Accept-Encoding` header the same as any other HTTP header in the viewer request. By default, it's not included in the cache key and it's not included in origin requests. In this case, you can manually add `Accept-Encoding` to the headers whitelist like any other HTTP header. |
| `HeadersConfig` | [CachePolicyHeadersConfig](shapes-1.md#cachepolicyheadersconfig) | yes |  | An object that determines whether any HTTP headers (and if so, which headers) are included in the cache key and in requests that CloudFront sends to the origin. |
| `CookiesConfig` | [CachePolicyCookiesConfig](shapes-1.md#cachepolicycookiesconfig) | yes |  | An object that determines whether any cookies in viewer requests (and if so, which cookies) are included in the cache key and in requests that CloudFront sends to the origin. |
| `QueryStringsConfig` | [CachePolicyQueryStringsConfig](shapes-2.md#cachepolicyquerystringsconfig) | yes |  | An object that determines whether any URL query strings in viewer requests (and if so, which query strings) are included in the cache key and in requests that CloudFront sends to the origin. |

### Paths

- Kind: structure
- A complex type that contains information about the objects that you want to invalidate using paths and tags. For more information, see [Specifying the Objects to Invalidate](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Invalidation.html#invalidation-specifying-objects) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of invalidation paths specified for the objects that you want to invalidate. |
| `Items` | list<string> | no |  | A complex type that contains a list of the paths and tags that you want to invalidate. |

### PreconditionFailed

- Kind: structure (error, client, HTTP 412)
- The precondition in one or more of the request fields evaluated to `false`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PriceClass

- Kind: enum

| Value | Description |
|---|---|
| `PriceClass_100` |  |
| `PriceClass_200` |  |
| `PriceClass_All` |  |
| `None` |  |

### PublicKey

- Kind: structure
- A public key that you can use with [signed URLs and signed cookies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PrivateContent.html), or with [field-level encryption](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/field-level-encryption.html).<br>CloudFront supports signed URLs and signed cookies with RSA 2048 or ECDSA 256 key signatures. Field-level encryption is only compatible with RSA 2048 key signatures.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The identifier of the public key. |
| `CreatedTime` | timestamp | yes |  | The date and time when the public key was uploaded. |
| `PublicKeyConfig` | [PublicKeyConfig](shapes-2.md#publickeyconfig) | yes |  | Configuration information about a public key that you can use with [signed URLs and signed cookies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PrivateContent.html), or with [field-level encryption](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/field-level-encryption.html). |

### PublicKeyAlreadyExists

- Kind: structure (error, client, HTTP 409)
- The specified public key already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PublicKeyConfig

- Kind: structure
- Configuration information about a public key that you can use with [signed URLs and signed cookies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PrivateContent.html), or with [field-level encryption](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/field-level-encryption.html).<br>CloudFront supports signed URLs and signed cookies with RSA 2048 or ECDSA 256 key signatures. Field-level encryption is only compatible with RSA 2048 key signatures.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CallerReference` | string | yes |  | A string included in the request to help make sure that the request can't be replayed. |
| `Name` | string | yes |  | A name to help identify the public key. |
| `EncodedKey` | string | yes |  | The public key that you can use with [signed URLs and signed cookies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PrivateContent.html), or with [field-level encryption](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/field-level-encryption.html). |
| `Comment` | string | no |  | A comment to describe the public key. The comment cannot be longer than 128 characters. |

### PublicKeyInUse

- Kind: structure (error, client, HTTP 409)
- The specified public key is in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PublicKeyList

- Kind: structure
- A list of public keys that you can use with [signed URLs and signed cookies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/PrivateContent.html), or with [field-level encryption](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/field-level-encryption.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no |  | If there are more elements to be listed, this element is present and contains the value that you can use for the `Marker` request parameter to continue listing your public keys where you left off. |
| `MaxItems` | integer | yes |  | The maximum number of public keys you want in the response. |
| `Quantity` | integer | yes |  | The number of public keys in the list. |
| `Items` | list<[PublicKeySummary](shapes-2.md#publickeysummary)> | no |  | A list of public keys. |

### PublicKeySummary

- Kind: structure
- Contains information about a public key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The identifier of the public key. |
| `Name` | string | yes |  | A name to help identify the public key. |
| `CreatedTime` | timestamp | yes |  | The date and time when the public key was uploaded. |
| `EncodedKey` | string | yes |  | The public key. |
| `Comment` | string | no |  | A comment to describe the public key. The comment cannot be longer than 128 characters. |

### QueryArgProfile

- Kind: structure
- Query argument-profile mapping for field-level encryption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `QueryArg` | string | yes |  | Query argument for field-level encryption query argument-profile mapping. |
| `ProfileId` | string | yes |  | ID of profile to use for field-level encryption query argument-profile mapping |

### QueryArgProfileConfig

- Kind: structure
- Configuration for query argument-profile mapping for field-level encryption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ForwardWhenQueryArgProfileIsUnknown` | boolean | yes |  | Flag to set if you want a request to be forwarded to the origin even if the profile specified by the field-level encryption query argument, fle-profile, is unknown. |
| `QueryArgProfiles` | [QueryArgProfiles](shapes-2.md#queryargprofiles) | no |  | Profiles specified for query argument-profile mapping for field-level encryption. |

### QueryArgProfileEmpty

- Kind: structure (error, client, HTTP 400)
- No profile specified for the field-level encryption query argument.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### QueryArgProfiles

- Kind: structure
- Query argument-profile mapping for field-level encryption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | Number of profiles for query argument-profile mapping for field-level encryption. |
| `Items` | list<[QueryArgProfile](shapes-2.md#queryargprofile)> | no |  | Number of items for query argument-profile mapping for field-level encryption. |

### QueryStringCacheKeys

- Kind: structure
- This field is deprecated. We recommend that you use a cache policy or an origin request policy instead of this field.<br>If you want to include query strings in the cache key, use `QueryStringsConfig` in a cache policy. See `CachePolicy`.<br>If you want to send query strings to the origin but not include them in the cache key, use `QueryStringsConfig` in an origin request policy. See `OriginRequestPolicy`.<br>A complex type that contains information about the query string parameters that you want CloudFront to use for caching for a cache behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of `whitelisted` query string parameters for a cache behavior. |
| `Items` | list<string> | no |  | A list that contains the query string parameters that you want CloudFront to use as a basis for caching for a cache behavior. If `Quantity` is 0, you can omit `Items`. |

### QueryStringNames

- Kind: structure
- Contains a list of query string names.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of query string names in the `Items` list. |
| `Items` | list<string> | no |  | A list of query string names. |

### RealtimeLogConfig

- Kind: structure
- A real-time log configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ARN` | string | yes |  | The Amazon Resource Name (ARN) of this real-time log configuration. |
| `Name` | string | yes |  | The unique name of this real-time log configuration. |
| `SamplingRate` | long | yes |  | The sampling rate for this real-time log configuration. The sampling rate determines the percentage of viewer requests that are represented in the real-time log data. The sampling rate is an integer between 1 and 100, inclusive. |
| `EndPoints` | list<[EndPoint](shapes-2.md#endpoint)> | yes |  | Contains information about the Amazon Kinesis data stream where you are sending real-time log data for this real-time log configuration. |
| `Fields` | list<string> | yes |  | A list of fields that are included in each real-time log record. In an API response, the fields are provided in the same order in which they are sent to the Amazon Kinesis data stream.<br>For more information about fields, see [Real-time log configuration fields](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/real-time-logs.html#understand-real-time-log-config-fields) in the Amazon CloudFront Developer Guide. |

### RealtimeLogConfigAlreadyExists

- Kind: structure (error, client, HTTP 409)
- A real-time log configuration with this name already exists. You must provide a unique name. To modify an existing real-time log configuration, use `UpdateRealtimeLogConfig`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### RealtimeLogConfigInUse

- Kind: structure (error, client, HTTP 400)
- Cannot delete the real-time log configuration because it is attached to one or more cache behaviors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### RealtimeLogConfigOwnerMismatch

- Kind: structure (error, client, HTTP 401)
- The specified real-time log configuration belongs to a different Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### RealtimeLogConfigs

- Kind: structure
- A list of real-time log configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxItems` | integer | yes |  | The maximum number of real-time log configurations requested. |
| `Items` | list<[RealtimeLogConfig](shapes-2.md#realtimelogconfig)> | no |  | Contains the list of real-time log configurations. |
| `IsTruncated` | boolean | yes |  | A flag that indicates whether there are more real-time log configurations than are contained in this list. |
| `Marker` | string | yes |  | This parameter indicates where this list of real-time log configurations begins. This list includes real-time log configurations that occur after the marker. |
| `NextMarker` | string | no |  | If there are more items in the list than are in this response, this element is present. It contains the value that you should use in the `Marker` field of a subsequent request to continue listing real-time log configurations where you left off. |

### RealtimeMetricsSubscriptionConfig

- Kind: structure
- A subscription configuration for additional CloudWatch metrics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RealtimeMetricsSubscriptionStatus` | [RealtimeMetricsSubscriptionStatus](shapes-2.md#realtimemetricssubscriptionstatus) | yes |  | A flag that indicates whether additional CloudWatch metrics are enabled for a given CloudFront distribution. |

### RealtimeMetricsSubscriptionStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### ReferrerPolicyList

- Kind: enum

| Value | Description |
|---|---|
| `no-referrer` |  |
| `no-referrer-when-downgrade` |  |
| `origin` |  |
| `origin-when-cross-origin` |  |
| `same-origin` |  |
| `strict-origin` |  |
| `strict-origin-when-cross-origin` |  |
| `unsafe-url` |  |

### ResourceInUse

- Kind: structure (error, client, HTTP 409)
- Cannot delete this resource because it is in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceNotDisabled

- Kind: structure (error, client, HTTP 409)
- The specified CloudFront resource hasn't been disabled yet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResponseHeadersPolicy

- Kind: structure
- A response headers policy.<br>A response headers policy contains information about a set of HTTP response headers.<br>After you create a response headers policy, you can use its ID to attach it to one or more cache behaviors in a CloudFront distribution. When it's attached to a cache behavior, the response headers policy affects the HTTP headers that CloudFront includes in HTTP responses to requests that match the cache behavior. CloudFront adds or removes response headers according to the configuration of the response headers policy.<br>For more information, see [Adding or removing HTTP headers in CloudFront responses](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/modifying-response-headers.html) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The identifier for the response headers policy. |
| `LastModifiedTime` | timestamp | yes |  | The date and time when the response headers policy was last modified. |
| `ResponseHeadersPolicyConfig` | [ResponseHeadersPolicyConfig](shapes-2.md#responseheaderspolicyconfig) | yes |  | A response headers policy configuration. |

### ResponseHeadersPolicyAccessControlAllowHeaders

- Kind: structure
- A list of HTTP header names that CloudFront includes as values for the `Access-Control-Allow-Headers` HTTP response header.<br>For more information about the `Access-Control-Allow-Headers` HTTP response header, see [Access-Control-Allow-Headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Access-Control-Allow-Headers) in the MDN Web Docs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of HTTP header names in the list. |
| `Items` | list<string> | yes |  | The list of HTTP header names. You can specify `*` to allow all headers. |

### ResponseHeadersPolicyAccessControlAllowMethods

- Kind: structure
- A list of HTTP methods that CloudFront includes as values for the `Access-Control-Allow-Methods` HTTP response header.<br>For more information about the `Access-Control-Allow-Methods` HTTP response header, see [Access-Control-Allow-Methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Access-Control-Allow-Methods) in the MDN Web Docs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of HTTP methods in the list. |
| `Items` | list<[ResponseHeadersPolicyAccessControlAllowMethodsValues](shapes-2.md#responseheaderspolicyaccesscontrolallowmethodsvalues)> | yes |  | The list of HTTP methods. Valid values are:<br>- `GET`<br>- `DELETE`<br>- `HEAD`<br>- `OPTIONS`<br>- `PATCH`<br>- `POST`<br>- `PUT`<br>- `ALL`<br>`ALL` is a special value that includes all of the listed HTTP methods. |

### ResponseHeadersPolicyAccessControlAllowMethodsValues

- Kind: enum

| Value | Description |
|---|---|
| `GET` |  |
| `POST` |  |
| `OPTIONS` |  |
| `PUT` |  |
| `DELETE` |  |
| `PATCH` |  |
| `HEAD` |  |
| `ALL` |  |

### ResponseHeadersPolicyAccessControlAllowOrigins

- Kind: structure
- A list of origins (domain names) that CloudFront can use as the value for the `Access-Control-Allow-Origin` HTTP response header.<br>For more information about the `Access-Control-Allow-Origin` HTTP response header, see [Access-Control-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Access-Control-Allow-Origin) in the MDN Web Docs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of origins in the list. |
| `Items` | list<string> | yes |  | The list of origins (domain names). You can specify `*` to allow all origins. |

### ResponseHeadersPolicyAccessControlExposeHeaders

- Kind: structure
- A list of HTTP headers that CloudFront includes as values for the `Access-Control-Expose-Headers` HTTP response header.<br>For more information about the `Access-Control-Expose-Headers` HTTP response header, see [Access-Control-Expose-Headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Access-Control-Expose-Headers) in the MDN Web Docs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of HTTP headers in the list. |
| `Items` | list<string> | no |  | The list of HTTP headers. You can specify `*` to expose all headers. |

### ResponseHeadersPolicyAlreadyExists

- Kind: structure (error, client, HTTP 409)
- A response headers policy with this name already exists. You must provide a unique name. To modify an existing response headers policy, use `UpdateResponseHeadersPolicy`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResponseHeadersPolicyConfig

- Kind: structure
- A response headers policy configuration.<br>A response headers policy configuration contains metadata about the response headers policy, and configurations for sets of HTTP response headers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Comment` | string | no |  | A comment to describe the response headers policy.<br>The comment cannot be longer than 128 characters. |
| `Name` | string | yes |  | A name to identify the response headers policy.<br>The name must be unique for response headers policies in this Amazon Web Services account. |
| `CorsConfig` | [ResponseHeadersPolicyCorsConfig](shapes-2.md#responseheaderspolicycorsconfig) | no |  | A configuration for a set of HTTP response headers that are used for cross-origin resource sharing (CORS). |
| `SecurityHeadersConfig` | [ResponseHeadersPolicySecurityHeadersConfig](shapes-2.md#responseheaderspolicysecurityheadersconfig) | no |  | A configuration for a set of security-related HTTP response headers. |
| `ServerTimingHeadersConfig` | [ResponseHeadersPolicyServerTimingHeadersConfig](shapes-2.md#responseheaderspolicyservertimingheadersconfig) | no |  | A configuration for enabling the `Server-Timing` header in HTTP responses sent from CloudFront. |
| `CustomHeadersConfig` | [ResponseHeadersPolicyCustomHeadersConfig](shapes-2.md#responseheaderspolicycustomheadersconfig) | no |  | A configuration for a set of custom HTTP response headers. |
| `RemoveHeadersConfig` | [ResponseHeadersPolicyRemoveHeadersConfig](shapes-2.md#responseheaderspolicyremoveheadersconfig) | no |  | A configuration for a set of HTTP headers to remove from the HTTP response. |

### ResponseHeadersPolicyContentSecurityPolicy

- Kind: structure
- The policy directives and their values that CloudFront includes as values for the `Content-Security-Policy` HTTP response header.<br>For more information about the `Content-Security-Policy` HTTP response header, see [Content-Security-Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Security-Policy) in the MDN Web Docs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Override` | boolean | yes |  | A Boolean that determines whether CloudFront overrides the `Content-Security-Policy` HTTP response header received from the origin with the one specified in this response headers policy. |
| `ContentSecurityPolicy` | string | yes |  | The policy directives and their values that CloudFront includes as values for the `Content-Security-Policy` HTTP response header. |

### ResponseHeadersPolicyContentTypeOptions

- Kind: structure
- Determines whether CloudFront includes the `X-Content-Type-Options` HTTP response header with its value set to `nosniff`.<br>For more information about the `X-Content-Type-Options` HTTP response header, see [X-Content-Type-Options](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/X-Content-Type-Options) in the MDN Web Docs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Override` | boolean | yes |  | A Boolean that determines whether CloudFront overrides the `X-Content-Type-Options` HTTP response header received from the origin with the one specified in this response headers policy. |

### ResponseHeadersPolicyCorsConfig

- Kind: structure
- A configuration for a set of HTTP response headers that are used for cross-origin resource sharing (CORS). CloudFront adds these headers to HTTP responses that it sends for CORS requests that match a cache behavior associated with this response headers policy.<br>For more information about CORS, see [Cross-Origin Resource Sharing (CORS)](https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS) in the MDN Web Docs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessControlAllowOrigins` | [ResponseHeadersPolicyAccessControlAllowOrigins](shapes-2.md#responseheaderspolicyaccesscontrolalloworigins) | yes |  | A list of origins (domain names) that CloudFront can use as the value for the `Access-Control-Allow-Origin` HTTP response header.<br>For more information about the `Access-Control-Allow-Origin` HTTP response header, see [Access-Control-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Access-Control-Allow-Origin) in the MDN Web Docs. |
| `AccessControlAllowHeaders` | [ResponseHeadersPolicyAccessControlAllowHeaders](shapes-2.md#responseheaderspolicyaccesscontrolallowheaders) | yes |  | A list of HTTP header names that CloudFront includes as values for the `Access-Control-Allow-Headers` HTTP response header.<br>For more information about the `Access-Control-Allow-Headers` HTTP response header, see [Access-Control-Allow-Headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Access-Control-Allow-Headers) in the MDN Web Docs. |
| `AccessControlAllowMethods` | [ResponseHeadersPolicyAccessControlAllowMethods](shapes-2.md#responseheaderspolicyaccesscontrolallowmethods) | yes |  | A list of HTTP methods that CloudFront includes as values for the `Access-Control-Allow-Methods` HTTP response header.<br>For more information about the `Access-Control-Allow-Methods` HTTP response header, see [Access-Control-Allow-Methods](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Access-Control-Allow-Methods) in the MDN Web Docs. |
| `AccessControlAllowCredentials` | boolean | yes |  | A Boolean that CloudFront uses as the value for the `Access-Control-Allow-Credentials` HTTP response header.<br>For more information about the `Access-Control-Allow-Credentials` HTTP response header, see [Access-Control-Allow-Credentials](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Access-Control-Allow-Credentials) in the MDN Web Docs. |
| `AccessControlExposeHeaders` | [ResponseHeadersPolicyAccessControlExposeHeaders](shapes-2.md#responseheaderspolicyaccesscontrolexposeheaders) | no |  | A list of HTTP headers that CloudFront includes as values for the `Access-Control-Expose-Headers` HTTP response header.<br>For more information about the `Access-Control-Expose-Headers` HTTP response header, see [Access-Control-Expose-Headers](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Access-Control-Expose-Headers) in the MDN Web Docs. |
| `AccessControlMaxAgeSec` | integer | no |  | A number that CloudFront uses as the value for the `Access-Control-Max-Age` HTTP response header.<br>For more information about the `Access-Control-Max-Age` HTTP response header, see [Access-Control-Max-Age](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Access-Control-Max-Age) in the MDN Web Docs. |
| `OriginOverride` | boolean | yes |  | A Boolean that determines whether CloudFront overrides HTTP response headers received from the origin with the ones specified in this response headers policy. |

### ResponseHeadersPolicyCustomHeader

- Kind: structure
- An HTTP response header name and its value. CloudFront includes this header in HTTP responses that it sends for requests that match a cache behavior that's associated with this response headers policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Header` | string | yes |  | The HTTP response header name. |
| `Value` | string | yes |  | The value for the HTTP response header. |
| `Override` | boolean | yes |  | A Boolean that determines whether CloudFront overrides a response header with the same name received from the origin with the header specified here. |

### ResponseHeadersPolicyCustomHeadersConfig

- Kind: structure
- A list of HTTP response header names and their values. CloudFront includes these headers in HTTP responses that it sends for requests that match a cache behavior that's associated with this response headers policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of HTTP response headers in the list. |
| `Items` | list<[ResponseHeadersPolicyCustomHeader](shapes-2.md#responseheaderspolicycustomheader)> | no |  | The list of HTTP response headers and their values. |

### ResponseHeadersPolicyFrameOptions

- Kind: structure
- Determines whether CloudFront includes the `X-Frame-Options` HTTP response header and the header's value.<br>For more information about the `X-Frame-Options` HTTP response header, see [X-Frame-Options](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/X-Frame-Options) in the MDN Web Docs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Override` | boolean | yes |  | A Boolean that determines whether CloudFront overrides the `X-Frame-Options` HTTP response header received from the origin with the one specified in this response headers policy. |
| `FrameOption` | [FrameOptionsList](shapes-1.md#frameoptionslist) | yes |  | The value of the `X-Frame-Options` HTTP response header. Valid values are `DENY` and `SAMEORIGIN`.<br>For more information about these values, see [X-Frame-Options](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/X-Frame-Options) in the MDN Web Docs. |

### ResponseHeadersPolicyInUse

- Kind: structure (error, client, HTTP 409)
- Cannot delete the response headers policy because it is attached to one or more cache behaviors in a CloudFront distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResponseHeadersPolicyList

- Kind: structure
- A list of response headers policies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextMarker` | string | no |  | If there are more items in the list than are in this response, this element is present. It contains the value that you should use in the `Marker` field of a subsequent request to continue listing response headers policies where you left off. |
| `MaxItems` | integer | yes |  | The maximum number of response headers policies requested. |
| `Quantity` | integer | yes |  | The number of response headers policies returned. |
| `Items` | list<[ResponseHeadersPolicySummary](shapes-2.md#responseheaderspolicysummary)> | no |  | The response headers policies in the list. |

### ResponseHeadersPolicyReferrerPolicy

- Kind: structure
- Determines whether CloudFront includes the `Referrer-Policy` HTTP response header and the header's value.<br>For more information about the `Referrer-Policy` HTTP response header, see [Referrer-Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Referrer-Policy) in the MDN Web Docs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Override` | boolean | yes |  | A Boolean that determines whether CloudFront overrides the `Referrer-Policy` HTTP response header received from the origin with the one specified in this response headers policy. |
| `ReferrerPolicy` | [ReferrerPolicyList](shapes-2.md#referrerpolicylist) | yes |  | The value of the `Referrer-Policy` HTTP response header. Valid values are:<br>- `no-referrer`<br>- `no-referrer-when-downgrade`<br>- `origin`<br>- `origin-when-cross-origin`<br>- `same-origin`<br>- `strict-origin`<br>- `strict-origin-when-cross-origin`<br>- `unsafe-url`<br>For more information about these values, see [Referrer-Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Referrer-Policy) in the MDN Web Docs. |

### ResponseHeadersPolicyRemoveHeader

- Kind: structure
- The name of an HTTP header that CloudFront removes from HTTP responses to requests that match the cache behavior that this response headers policy is attached to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Header` | string | yes |  | The HTTP header name. |

### ResponseHeadersPolicyRemoveHeadersConfig

- Kind: structure
- A list of HTTP header names that CloudFront removes from HTTP responses to requests that match the cache behavior that this response headers policy is attached to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Quantity` | integer | yes |  | The number of HTTP header names in the list. |
| `Items` | list<[ResponseHeadersPolicyRemoveHeader](shapes-2.md#responseheaderspolicyremoveheader)> | no |  | The list of HTTP header names. |

### ResponseHeadersPolicySecurityHeadersConfig

- Kind: structure
- A configuration for a set of security-related HTTP response headers. CloudFront adds these headers to HTTP responses that it sends for requests that match a cache behavior associated with this response headers policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `XSSProtection` | [ResponseHeadersPolicyXSSProtection](shapes-2.md#responseheaderspolicyxssprotection) | no |  | Determines whether CloudFront includes the `X-XSS-Protection` HTTP response header and the header's value.<br>For more information about the `X-XSS-Protection` HTTP response header, see [X-XSS-Protection](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/X-XSS-Protection) in the MDN Web Docs. |
| `FrameOptions` | [ResponseHeadersPolicyFrameOptions](shapes-2.md#responseheaderspolicyframeoptions) | no |  | Determines whether CloudFront includes the `X-Frame-Options` HTTP response header and the header's value.<br>For more information about the `X-Frame-Options` HTTP response header, see [X-Frame-Options](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/X-Frame-Options) in the MDN Web Docs. |
| `ReferrerPolicy` | [ResponseHeadersPolicyReferrerPolicy](shapes-2.md#responseheaderspolicyreferrerpolicy) | no |  | Determines whether CloudFront includes the `Referrer-Policy` HTTP response header and the header's value.<br>For more information about the `Referrer-Policy` HTTP response header, see [Referrer-Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Referrer-Policy) in the MDN Web Docs. |
| `ContentSecurityPolicy` | [ResponseHeadersPolicyContentSecurityPolicy](shapes-2.md#responseheaderspolicycontentsecuritypolicy) | no |  | The policy directives and their values that CloudFront includes as values for the `Content-Security-Policy` HTTP response header.<br>For more information about the `Content-Security-Policy` HTTP response header, see [Content-Security-Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Security-Policy) in the MDN Web Docs. |
| `ContentTypeOptions` | [ResponseHeadersPolicyContentTypeOptions](shapes-2.md#responseheaderspolicycontenttypeoptions) | no |  | Determines whether CloudFront includes the `X-Content-Type-Options` HTTP response header with its value set to `nosniff`.<br>For more information about the `X-Content-Type-Options` HTTP response header, see [X-Content-Type-Options](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/X-Content-Type-Options) in the MDN Web Docs. |
| `StrictTransportSecurity` | [ResponseHeadersPolicyStrictTransportSecurity](shapes-2.md#responseheaderspolicystricttransportsecurity) | no |  | Determines whether CloudFront includes the `Strict-Transport-Security` HTTP response header and the header's value.<br>For more information about the `Strict-Transport-Security` HTTP response header, see [Security headers](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/understanding-response-headers-policies.html#understanding-response-headers-policies-security) in the Amazon CloudFront Developer Guide and [Strict-Transport-Security](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Strict-Transport-Security) in the MDN Web Docs. |

### ResponseHeadersPolicyServerTimingHeadersConfig

- Kind: structure
- A configuration for enabling the `Server-Timing` header in HTTP responses sent from CloudFront. CloudFront adds this header to HTTP responses that it sends in response to requests that match a cache behavior that's associated with this response headers policy.<br>You can use the `Server-Timing` header to view metrics that can help you gain insights about the behavior and performance of CloudFront. For example, you can see which cache layer served a cache hit, or the first byte latency from the origin when there was a cache miss. You can use the metrics in the `Server-Timing` header to troubleshoot issues or test the efficiency of your CloudFront configuration. For more information, see [Server-Timing header](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/understanding-response-headers-policies.html#server-timing-header) in the Amazon CloudFront Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | yes |  | A Boolean that determines whether CloudFront adds the `Server-Timing` header to HTTP responses that it sends in response to requests that match a cache behavior that's associated with this response headers policy. |
| `SamplingRate` | double | no | range 0.0..100.0 | A number 0–100 (inclusive) that specifies the percentage of responses that you want CloudFront to add the `Server-Timing` header to. When you set the sampling rate to 100, CloudFront adds the `Server-Timing` header to the HTTP response for every request that matches the cache behavior that this response headers policy is attached to. When you set it to 50, CloudFront adds the header to 50% of the responses for requests that match the cache behavior. You can set the sampling rate to any number 0–100 with up to four decimal places. |

### ResponseHeadersPolicyStrictTransportSecurity

- Kind: structure
- Determines whether CloudFront includes the `Strict-Transport-Security` HTTP response header and the header's value.<br>For more information about the `Strict-Transport-Security` HTTP response header, see [Strict-Transport-Security](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Strict-Transport-Security) in the MDN Web Docs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Override` | boolean | yes |  | A Boolean that determines whether CloudFront overrides the `Strict-Transport-Security` HTTP response header received from the origin with the one specified in this response headers policy. |
| `IncludeSubdomains` | boolean | no |  | A Boolean that determines whether CloudFront includes the `includeSubDomains` directive in the `Strict-Transport-Security` HTTP response header. |
| `Preload` | boolean | no |  | A Boolean that determines whether CloudFront includes the `preload` directive in the `Strict-Transport-Security` HTTP response header. |
| `AccessControlMaxAgeSec` | integer | yes |  | A number that CloudFront uses as the value for the `max-age` directive in the `Strict-Transport-Security` HTTP response header. |

### ResponseHeadersPolicySummary

- Kind: structure
- Contains a response headers policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ResponseHeadersPolicyType](shapes-2.md#responseheaderspolicytype) | yes |  | The type of response headers policy, either `managed` (created by Amazon Web Services) or `custom` (created in this Amazon Web Services account). |
| `ResponseHeadersPolicy` | [ResponseHeadersPolicy](shapes-2.md#responseheaderspolicy) | yes |  | The response headers policy. |

### ResponseHeadersPolicyType

- Kind: enum

| Value | Description |
|---|---|
| `managed` |  |
| `custom` |  |

### ResponseHeadersPolicyXSSProtection

- Kind: structure
- Determines whether CloudFront includes the `X-XSS-Protection` HTTP response header and the header's value.<br>For more information about the `X-XSS-Protection` HTTP response header, see [X-XSS-Protection](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/X-XSS-Protection) in the MDN Web Docs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Override` | boolean | yes |  | A Boolean that determines whether CloudFront overrides the `X-XSS-Protection` HTTP response header received from the origin with the one specified in this response headers policy. |
| `Protection` | boolean | yes |  | A Boolean that determines the value of the `X-XSS-Protection` HTTP response header. When this setting is `true`, the value of the `X-XSS-Protection` header is `1`. When this setting is `false`, the value of the `X-XSS-Protection` header is `0`.<br>For more information about these settings, see [X-XSS-Protection](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/X-XSS-Protection) in the MDN Web Docs. |
| `ModeBlock` | boolean | no |  | A Boolean that determines whether CloudFront includes the `mode=block` directive in the `X-XSS-Protection` header.<br>For more information about this directive, see [X-XSS-Protection](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/X-XSS-Protection) in the MDN Web Docs. |
| `ReportUri` | string | no |  | A reporting URI, which CloudFront uses as the value of the `report` directive in the `X-XSS-Protection` header.<br>You cannot specify a `ReportUri` when `ModeBlock` is `true`.<br>For more information about using a reporting URL, see [X-XSS-Protection](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/X-XSS-Protection) in the MDN Web Docs. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: the model description of the data type `ForwardedValues` says "This field is deprecated. We recommend that you use a cache policy or an origin request policy instead of this field.".
- Deprecated: members of the data type `ForwardedValues`: the model description of `QueryString` says "This field is deprecated. We recommend that you use a cache policy or an origin request policy instead of this field."; the model description of `Cookies` says "This field is deprecated. We recommend that you use a cache policy or an origin request policy instead of this field."; the model description of `Headers` says "This field is deprecated. We recommend that you use a cache policy or an origin request policy instead of this field."; the model description of `QueryStringCacheKeys` says "This field is deprecated. We recommend that you use a cache policy or an origin request policy instead of this field.".
- Deprecated: the model description of the data type `QueryStringCacheKeys` says "This field is deprecated. We recommend that you use a cache policy or an origin request policy instead of this field.".

## Related

- [README](README.md)
