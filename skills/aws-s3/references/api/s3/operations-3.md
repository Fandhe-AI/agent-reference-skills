---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3/service/2006-03-01/s3-2006-03-01.json
---

# Amazon Simple Storage Service operations (s3) (part 3/4)

## Signature / Usage

Operations of `s3` (sdkId `S3`, protocol `restXml`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ListMultipartUploads`

- This operation lists in-progress multipart uploads in a bucket. An in-progress multipart upload is a multipart upload that has been initiated by the `CreateMultipartUpload` request, but has not yet been completed or aborted.<br>Note:<br>Directory buckets - If multipart uploads in a directory bucket are in progress, you can't delete the bucket until all the in-progress multipart uploads are aborted or completed. To delete these in-progress multipart uploads, use the `ListMultipartUploads` operation to list the in-progress multipart uploads in the bucket and use the `AbortMultipartUpload` operation to abort all the in-progress multipart uploads.<br>The `ListMultipartUploads` operation returns a maximum of 1,000 multipart uploads in the response. The limit of 1,000 multipart uploads is also the default value. You can further limit the number of uploads in a response by specifying the `max-uploads` request parameter. If there are more than 1,000 multipart uploads that satisfy your `ListMultipartUploads` request, the response returns an `IsTruncated` element with the value of `true`, a `NextKeyMarker` element, and a `NextUploadIdMarker` element. To list the remaining multipart uploads, you need to make subsequent `ListMultipartUploads` requests. In these requests, include two query parameters: `key-marker` and `upload-id-marker`. Set the value of `key-marker` to the `NextKeyMarker` value from the previous response. Similarly, set the value of `upload-id-marker` to the `NextUploadIdMarker` value from the previous response.<br>Note:<br>Directory buckets - The `upload-id-marker` element and the `NextUploadIdMarker` element aren't supported by directory buckets. To list the additional multipart uploads, you only need to set the value of `key-marker` to the `NextKeyMarker` value from the previous response.<br>For more information about multipart uploads, see [Uploading Objects Using Multipart Upload](https://docs.aws.amazon.com/AmazonS3/latest/dev/uploadobjusingmpu.html) in the Amazon S3 User Guide.<br>Note:<br>Directory buckets - For directory buckets, you must make requests for this API operation to the Zonal endpoint. These endpoints support virtual-hosted-style requests in the format `https://amzn-s3-demo-bucket.s3express-zone-id.region-code.amazonaws.com/key-name`. Path-style requests are not supported. For more information about endpoints in Availability Zones, see [Regional and Zonal endpoints for directory buckets in Availability Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/endpoint-directory-buckets-AZ.html) in the Amazon S3 User Guide. For more information about endpoints in Local Zones, see [Concepts for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html) in the Amazon S3 User Guide.<br>Permissions<br>- General purpose bucket permissions - For information about permissions required to use the multipart upload API, see [Multipart Upload and Permissions](https://docs.aws.amazon.com/AmazonS3/latest/dev/mpuAndPermissions.html) in the Amazon S3 User Guide.<br>- Directory bucket permissions - To grant access to this API operation on a directory bucket, we recommend that you use the [`CreateSession`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateSession.html) API operation for session-based authorization. Specifically, you grant the `s3express:CreateSession` permission to the directory bucket in a bucket policy or an IAM identity-based policy. Then, you make the `CreateSession` API call on the bucket to obtain a session token. With the session token in your request header, you can make API requests to this operation. After the session token expires, you make another `CreateSession` API call to generate a new session token for use. Amazon Web Services CLI or SDKs create session and refresh the session token automatically to avoid service interruptions when a session expires. For more information about authorization, see [`CreateSession`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateSession.html).<br>Sorting of multipart uploads in response<br>- General purpose bucket - In the `ListMultipartUploads` response, the multipart uploads are sorted based on two criteria:<br>- Key-based sorting - Multipart uploads are initially sorted in ascending order based on their object keys.<br>- Time-based sorting - For uploads that share the same object key, they are further sorted in ascending order based on the upload initiation time. Among uploads with the same key, the one that was initiated first will appear before the ones that were initiated later.<br>- Directory bucket - In the `ListMultipartUploads` response, the multipart uploads aren't sorted lexicographically based on the object keys.<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `Bucket-name.s3express-zone-id.region-code.amazonaws.com`.<br>The following operations are related to `ListMultipartUploads`:<br>- [CreateMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateMultipartUpload.html)<br>- [UploadPart](https://docs.aws.amazon.com/AmazonS3/latest/API/API_UploadPart.html)<br>- [CompleteMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CompleteMultipartUpload.html)<br>- [ListParts](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListParts.html)<br>- [AbortMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_AbortMultipartUpload.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?uploads` (success 200)
- CLI: `aws s3api list-multipart-uploads`
- boto3: `list_multipart_uploads` (client `s3`)
- IAM actions: `s3:ListBucketMultipartUploads`, `s3-object-lambda:ListBucketMultipartUploads`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3express:CreateSession`

Request (`ListMultipartUploadsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket to which the multipart upload was initiated.<br>Directory buckets - When you use this operation with a directory bucket, you must use virtual-hosted-style requests in the format `Bucket-name.s3express-zone-id.region-code.amazonaws.com`. Path-style requests are not supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must follow the format `bucket-base-name--zone-id--x-s3` (for example, `amzn-s3-demo-bucket--usw2-az1--x-s3`). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the Amazon S3 User Guide.<br>Access points - When you use this action with an access point for general purpose buckets, you must provide the alias of the access point in place of the bucket name or specify the access point ARN. When you use this action with an access point for directory buckets, you must provide the access point name in place of the bucket name. When using the access point ARN, you must direct requests to the access point hostname. The access point hostname takes the form AccessPointName-AccountId.s3-accesspoint.Region.amazonaws.com. When using this action with an access point through the Amazon Web Services SDKs, you provide the access point ARN in place of the bucket name. For more information about access point ARNs, see [Using access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-access-points.html) in the Amazon S3 User Guide.<br>Note:<br>Object Lambda access points are not supported by directory buckets.<br>S3 on Outposts - When you use this action with S3 on Outposts, you must direct requests to the S3 on Outposts hostname. The S3 on Outposts hostname takes the form `AccessPointName-AccountId.outpostID.s3-outposts.Region.amazonaws.com`. When you use this action with S3 on Outposts, the destination bucket must be the Outposts access point ARN or the access point alias. For more information about S3 on Outposts, see [What is S3 on Outposts?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the Amazon S3 User Guide. |
| `Delimiter` | string | query `delimiter` | no |  | Character you use to group keys.<br>All keys that contain the same string between the prefix, if specified, and the first occurrence of the delimiter after the prefix are grouped under a single result element, `CommonPrefixes`. If you don't specify the prefix parameter, then the substring starts at the beginning of the key. The keys that are grouped under `CommonPrefixes` result element are not returned elsewhere in the response.<br>`CommonPrefixes` is filtered out from results if it is not lexicographically greater than the key-marker.<br>Note:<br>Directory buckets - For directory buckets, `/` is the only supported delimiter. |
| `EncodingType` | [EncodingType](shapes-1.md#encodingtype) | query `encoding-type` | no |  |  |
| `KeyMarker` | string | query `key-marker` | no |  | Specifies the multipart upload after which listing should begin.<br>Note:<br>- General purpose buckets - For general purpose buckets, `key-marker` is an object key. Together with `upload-id-marker`, this parameter specifies the multipart upload after which listing should begin.<br>If `upload-id-marker` is not specified, only the keys lexicographically greater than the specified `key-marker` will be included in the list.<br>If `upload-id-marker` is specified, any multipart uploads for a key equal to the `key-marker` might also be included, provided those multipart uploads have upload IDs lexicographically greater than the specified `upload-id-marker`.<br>- Directory buckets - For directory buckets, `key-marker` is obfuscated and isn't a real object key. The `upload-id-marker` parameter isn't supported by directory buckets. To list the additional multipart uploads, you only need to set the value of `key-marker` to the `NextKeyMarker` value from the previous response.<br>In the `ListMultipartUploads` response, the multipart uploads aren't sorted lexicographically based on the object keys. |
| `MaxUploads` | integer | query `max-uploads` | no |  | Sets the maximum number of multipart uploads, from 1 to 1,000, to return in the response body. 1,000 is the maximum number of uploads that can be returned in a response. |
| `Prefix` | string | query `prefix` | no |  | Lists in-progress uploads only for those keys that begin with the specified prefix. You can use prefixes to separate a bucket into different grouping of keys. (You can think of using `prefix` to make groups in the same way that you'd use a folder in a file system.)<br>Note:<br>Directory buckets - For directory buckets, only prefixes that end in a delimiter (`/`) are supported. |
| `UploadIdMarker` | string | query `upload-id-marker` | no |  | Together with key-marker, specifies the multipart upload after which listing should begin. If key-marker is not specified, the upload-id-marker parameter is ignored. Otherwise, any multipart uploads for a key equal to the key-marker might be included in the list only if they have an upload ID lexicographically greater than the specified `upload-id-marker`.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |
| `RequestPayer` | [RequestPayer](shapes-2.md#requestpayer) | header `x-amz-request-payer` | no |  |  |

Response (`ListMultipartUploadsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | body |  | The name of the bucket to which the multipart upload was initiated. Does not return the access point ARN or access point alias if used. |
| `KeyMarker` | string | body |  | The key at or after which the listing began. |
| `UploadIdMarker` | string | body |  | Together with key-marker, specifies the multipart upload after which listing should begin. If key-marker is not specified, the upload-id-marker parameter is ignored. Otherwise, any multipart uploads for a key equal to the key-marker might be included in the list only if they have an upload ID lexicographically greater than the specified `upload-id-marker`.<br>Note:<br>This functionality is not supported for directory buckets. |
| `NextKeyMarker` | string | body |  | When a list is truncated, this element specifies the value that should be used for the key-marker request parameter in a subsequent request. |
| `Prefix` | string | body |  | When a prefix is provided in the request, this field contains the specified prefix. The result contains only keys starting with the specified prefix.<br>Note:<br>Directory buckets - For directory buckets, only prefixes that end in a delimiter (`/`) are supported. |
| `Delimiter` | string | body |  | Contains the delimiter you specified in the request. If you don't specify a delimiter in your request, this element is absent from the response.<br>Note:<br>Directory buckets - For directory buckets, `/` is the only supported delimiter. |
| `NextUploadIdMarker` | string | body |  | When a list is truncated, this element specifies the value that should be used for the `upload-id-marker` request parameter in a subsequent request.<br>Note:<br>This functionality is not supported for directory buckets. |
| `MaxUploads` | integer | body |  | Maximum number of multipart uploads that could have been included in the response. |
| `IsTruncated` | boolean | body |  | Indicates whether the returned list of multipart uploads is truncated. A value of true indicates that the list was truncated. The list can be truncated if the number of multipart uploads exceeds the limit allowed or specified by max uploads. |
| `Uploads` | list<[MultipartUpload](shapes-2.md#multipartupload)> | body |  | Container for elements related to a particular multipart upload. A response can contain zero or more `Upload` elements. |
| `CommonPrefixes` | list<[CommonPrefix](shapes-1.md#commonprefix)> | body |  | If you specify a delimiter in the request, then the result returns each distinct key prefix containing the delimiter in a `CommonPrefixes` element. The distinct key prefixes are returned in the `Prefix` child element.<br>Note:<br>Directory buckets - For directory buckets, only prefixes that end in a delimiter (`/`) are supported. |
| `EncodingType` | [EncodingType](shapes-1.md#encodingtype) | body |  | Encoding type used by Amazon S3 to encode object keys in the response.<br>If you specify the `encoding-type` request parameter, Amazon S3 includes this element in the response, and returns encoded key name values in the following response elements:<br>`Delimiter`, `KeyMarker`, `Prefix`, `NextKeyMarker`, `Key`. |
| `RequestCharged` | [RequestCharged](shapes-2.md#requestcharged) | header `x-amz-request-charged` |  |  |

Example from the model (`smithy.api#examples` of `ListMultipartUploads`, lines 39100-39148 of the model file, verbatim): List next set of multipart uploads when previous result is truncated

```json
          {
            "title": "List next set of multipart uploads when previous result is truncated",
            "documentation": "The following example specifies the upload-id-marker and key-marker from previous truncated response to retrieve next setup of multipart uploads.",
            "input": {
              "Bucket": "examplebucket",
              "KeyMarker": "nextkeyfrompreviousresponse",
              "MaxUploads": 2,
              "UploadIdMarker": "valuefrompreviousresponse"
            },
            "output": {
              "UploadIdMarker": "",
              "NextKeyMarker": "someobjectkey",
              "Bucket": "acl1",
              "NextUploadIdMarker": "examplelo91lv1iwvWpvCiJWugw2xXLPAD7Z8cJyX9.WiIRgNrdG6Ldsn.9FtS63TCl1Uf5faTB.1U5Ckcbmdw--",
              "Uploads": [
                {
                  "Initiator": {
                    "DisplayName": "ownder-display-name",
                    "ID": "examplee7a2f25102679df27bb0ae12b3f85be6f290b936c4393484be31bebcc"
                  },
                  "Initiated": "2014-05-01T05:40:58.000Z",
                  "UploadId": "gZ30jIqlUa.CInXklLQtSMJITdUnoZ1Y5GACB5UckOtspm5zbDMCkPF_qkfZzMiFZ6dksmcnqxJyIBvQMG9X9Q--",
                  "StorageClass": "STANDARD",
                  "Key": "JavaFile",
                  "Owner": {
                    "DisplayName": "mohanataws",
                    "ID": "852b113e7a2f25102679df27bb0ae12b3f85be6f290b936c4393484be31bebcc"
                  }
                },
                {
                  "Initiator": {
                    "DisplayName": "ownder-display-name",
                    "ID": "examplee7a2f25102679df27bb0ae12b3f85be6f290b936c4393484be31bebcc"
                  },
                  "Initiated": "2014-05-01T05:41:27.000Z",
                  "UploadId": "b7tZSqIlo91lv1iwvWpvCiJWugw2xXLPAD7Z8cJyX9.WiIRgNrdG6Ldsn.9FtS63TCl1Uf5faTB.1U5Ckcbmdw--",
                  "StorageClass": "STANDARD",
                  "Key": "JavaFile",
                  "Owner": {
                    "DisplayName": "ownder-display-name",
                    "ID": "examplee7a2f25102679df27bb0ae12b3f85be6f290b936c4393484be31bebcc"
                  }
                }
              ],
              "KeyMarker": "",
              "MaxUploads": 2,
              "IsTruncated": true
            }
          },
```

Example from the model (`smithy.api#examples` of `ListMultipartUploads`, lines 39149-39187 of the model file, verbatim): To list in-progress multipart uploads on a bucket

```json
          {
            "title": "To list in-progress multipart uploads on a bucket",
            "documentation": "The following example lists in-progress multipart uploads on a specific bucket.",
            "input": {
              "Bucket": "examplebucket"
            },
            "output": {
              "Uploads": [
                {
                  "Initiator": {
                    "DisplayName": "display-name",
                    "ID": "examplee7a2f25102679df27bb0ae12b3f85be6f290b936c4393484be31bebcc"
                  },
                  "Initiated": "2014-05-01T05:40:58.000Z",
                  "UploadId": "examplelUa.CInXklLQtSMJITdUnoZ1Y5GACB5UckOtspm5zbDMCkPF_qkfZzMiFZ6dksmcnqxJyIBvQMG9X9Q--",
                  "StorageClass": "STANDARD",
                  "Key": "JavaFile",
                  "Owner": {
                    "DisplayName": "display-name",
                    "ID": "examplee7a2f25102679df27bb0ae12b3f85be6f290b936c4393484be31bebcc"
                  }
                },
                {
                  "Initiator": {
                    "DisplayName": "display-name",
                    "ID": "examplee7a2f25102679df27bb0ae12b3f85be6f290b936c4393484be31bebcc"
                  },
                  "Initiated": "2014-05-01T05:41:27.000Z",
                  "UploadId": "examplelo91lv1iwvWpvCiJWugw2xXLPAD7Z8cJyX9.WiIRgNrdG6Ldsn.9FtS63TCl1Uf5faTB.1U5Ckcbmdw--",
                  "StorageClass": "STANDARD",
                  "Key": "JavaFile",
                  "Owner": {
                    "DisplayName": "display-name",
                    "ID": "examplee7a2f25102679df27bb0ae12b3f85be6f290b936c4393484be31bebcc"
                  }
                }
              ]
            }
          }
```

### `ListObjectAnnotations`

- Lists the annotations attached to an Amazon S3 object. Results are paginated, with a maximum of 1,000 annotations per object. Use the `AnnotationPrefix` parameter to filter the results by name prefix.<br>To use this operation, you must have the `s3:ListObjectAnnotations` permission.<br>Note:<br>Annotations are not supported by the following features: S3 Inventory Reports, API Gateway, S3 Storage Lens, Amazon S3 File Gateway, Amazon FSx, S3 on Outposts, and S3 Express One Zone (directory buckets).<br>The following operations are related to `ListObjectAnnotations`:<br>- [PutObjectAnnotation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectAnnotation.html)<br>- [GetObjectAnnotation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectAnnotation.html)<br>- [DeleteObjectAnnotation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteObjectAnnotation.html)
- HTTP: `GET /{Bucket}/{Key+}?annotation&x-id=ListObjectAnnotations` (success 200)
- CLI: `aws s3api list-object-annotations`
- boto3: `list_object_annotations` (client `s3`)
- IAM actions: `s3:ListObjectAnnotations`
- Paginated: inputToken `ContinuationToken`, outputToken `NextContinuationToken`, items `Annotations`, pageSize `MaxAnnotationResults`

Request (`ListObjectAnnotationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket that contains the object. |
| `Key` | string | uri | yes | length 1.. | The object key. |
| `VersionId` | string | query `versionId` | no |  | The version ID of the object. |
| `MaxAnnotationResults` | integer | query `max-annotation-results` | no | range 1..1000 | The maximum number of annotations to return in the response. Maximum is 1,000. |
| `AnnotationPrefix` | string | query `annotation-prefix` | no |  | Filter results to annotations whose name begins with the specified prefix. |
| `ContinuationToken` | string | query `continuation-token` | no |  | Continuation token returned by a previous request to retrieve the next page. |
| `RequestPayer` | [RequestPayer](shapes-2.md#requestpayer) | header `x-amz-request-payer` | no |  |  |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. |

Response (`ListObjectAnnotationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Annotations` | list<[AnnotationEntry](shapes-1.md#annotationentry)> | body |  | The list of annotations attached to the object. |
| `Bucket` | string | body |  | The bucket name. |
| `Key` | string | body | length 1.. | The object key. |
| `ObjectVersionId` | string | header `x-amz-object-version-id` |  | The version ID of the object. |
| `AnnotationPrefix` | string | body |  | The prefix used to filter the response. |
| `MaxAnnotationResults` | integer | body | range 1..1000 | The maximum number of annotations returned in the response. |
| `AnnotationCount` | integer | body |  | The number of annotations returned. |
| `ContinuationToken` | string | body |  | The continuation token used in this request. |
| `NextContinuationToken` | string | body |  | The continuation token to use to retrieve the next page of results. |
| `RequestCharged` | [RequestCharged](shapes-2.md#requestcharged) | header `x-amz-request-charged` |  |  |

Errors: [`InvalidPrefix`](shapes-1.md#invalidprefix), [`NoSuchBucket`](shapes-2.md#nosuchbucket), [`NoSuchKey`](shapes-2.md#nosuchkey)

### `ListObjectVersions`

- Note:<br>This operation is not supported for directory buckets.<br>Returns metadata about all versions of the objects in a bucket. You can also use request parameters as selection criteria to return metadata about a subset of all the object versions.<br>Important:<br>To use this operation, you must have permission to perform the `s3:ListBucketVersions` action. Be aware of the name difference.<br>Note:<br>A `200 OK` response can contain valid or invalid XML. Make sure to design your application to parse the contents of the response and handle it appropriately.<br>To use this operation, you must have READ access to the bucket.<br>The following operations are related to `ListObjectVersions`:<br>- [ListObjectsV2](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectsV2.html)<br>- [GetObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html)<br>- [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html)<br>- [DeleteObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteObject.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?versions` (success 200)
- CLI: `aws s3api list-object-versions`
- boto3: `list_object_versions` (client `s3`)
- IAM actions: `s3:ListBucketVersions`

Request (`ListObjectVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The bucket name that contains the objects. |
| `Delimiter` | string | query `delimiter` | no |  | A delimiter is a character that you specify to group keys. All keys that contain the same string between the `prefix` and the first occurrence of the delimiter are grouped under a single result element in `CommonPrefixes`. These groups are counted as one result against the `max-keys` limitation. These keys are not returned elsewhere in the response.<br>`CommonPrefixes` is filtered out from results if it is not lexicographically greater than the key-marker. |
| `EncodingType` | [EncodingType](shapes-1.md#encodingtype) | query `encoding-type` | no |  |  |
| `KeyMarker` | string | query `key-marker` | no |  | Specifies the key to start with when listing objects in a bucket. |
| `MaxKeys` | integer | query `max-keys` | no |  | Sets the maximum number of keys returned in the response. By default, the action returns up to 1,000 key names. The response might contain fewer keys but will never contain more. If additional keys satisfy the search criteria, but were not returned because `max-keys` was exceeded, the response contains `<isTruncated>true</isTruncated>`. To return the additional keys, see `key-marker` and `version-id-marker`. |
| `Prefix` | string | query `prefix` | no |  | Use this parameter to select only those keys that begin with the specified prefix. You can use prefixes to separate a bucket into different groupings of keys. (You can think of using `prefix` to make groups in the same way that you'd use a folder in a file system.) You can use `prefix` with `delimiter` to roll up numerous objects into a single result under `CommonPrefixes`. |
| `VersionIdMarker` | string | query `version-id-marker` | no |  | Specifies the object version you want to start listing from. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |
| `RequestPayer` | [RequestPayer](shapes-2.md#requestpayer) | header `x-amz-request-payer` | no |  |  |
| `OptionalObjectAttributes` | list<[OptionalObjectAttributes](shapes-2.md#optionalobjectattributes)> | header `x-amz-optional-object-attributes` | no |  | Specifies the optional fields that you want returned in the response. Fields that you do not specify are not returned. |

Response (`ListObjectVersionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IsTruncated` | boolean | body |  | A flag that indicates whether Amazon S3 returned all of the results that satisfied the search criteria. If your results were truncated, you can make a follow-up paginated request by using the `NextKeyMarker` and `NextVersionIdMarker` response parameters as a starting place in another request to return the rest of the results. |
| `KeyMarker` | string | body |  | Marks the last key returned in a truncated response. |
| `VersionIdMarker` | string | body |  | Marks the last version of the key returned in a truncated response. |
| `NextKeyMarker` | string | body |  | When the number of responses exceeds the value of `MaxKeys`, `NextKeyMarker` specifies the first key not returned that satisfies the search criteria. Use this value for the key-marker request parameter in a subsequent request. |
| `NextVersionIdMarker` | string | body |  | When the number of responses exceeds the value of `MaxKeys`, `NextVersionIdMarker` specifies the first object version not returned that satisfies the search criteria. Use this value for the `version-id-marker` request parameter in a subsequent request. |
| `Versions` | list<[ObjectVersion](shapes-2.md#objectversion)> | body |  | Container for version information. |
| `DeleteMarkers` | list<[DeleteMarkerEntry](shapes-1.md#deletemarkerentry)> | body |  | Container for an object that is a delete marker. To learn more about delete markers, see [Working with delete markers](https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeleteMarker.html). |
| `Name` | string | body |  | The bucket name. |
| `Prefix` | string | body |  | Selects objects that start with the value supplied by this parameter. |
| `Delimiter` | string | body |  | The delimiter grouping the included keys. A delimiter is a character that you specify to group keys. All keys that contain the same string between the prefix and the first occurrence of the delimiter are grouped under a single result element in `CommonPrefixes`. These groups are counted as one result against the `max-keys` limitation. These keys are not returned elsewhere in the response. |
| `MaxKeys` | integer | body |  | Specifies the maximum number of objects to return. |
| `CommonPrefixes` | list<[CommonPrefix](shapes-1.md#commonprefix)> | body |  | All of the keys rolled up into a common prefix count as a single return when calculating the number of returns. |
| `EncodingType` | [EncodingType](shapes-1.md#encodingtype) | body |  | Encoding type used by Amazon S3 to encode object key names in the XML response.<br>If you specify the `encoding-type` request parameter, Amazon S3 includes this element in the response, and returns encoded key name values in the following response elements:<br>`KeyMarker, NextKeyMarker, Prefix, Key`, and `Delimiter`. |
| `RequestCharged` | [RequestCharged](shapes-2.md#requestcharged) | header `x-amz-request-charged` |  |  |

Example from the model (`smithy.api#examples` of `ListObjectVersions`, lines 39544-39581 of the model file, verbatim): To list object versions

```json
          {
            "title": "To list object versions",
            "documentation": "The following example returns versions of an object with specific key name prefix.",
            "input": {
              "Bucket": "examplebucket",
              "Prefix": "HappyFace.jpg"
            },
            "output": {
              "Versions": [
                {
                  "LastModified": "2016-12-15T01:19:41.000Z",
                  "VersionId": "null",
                  "ETag": "\"6805f2cfc46c0f04559748bb039d69ae\"",
                  "StorageClass": "STANDARD",
                  "Key": "HappyFace.jpg",
                  "Owner": {
                    "DisplayName": "owner-display-name",
                    "ID": "examplee7a2f25102679df27bb0ae12b3f85be6f290b936c4393484be31bebcc"
                  },
                  "IsLatest": true,
                  "Size": 3191
                },
                {
                  "LastModified": "2016-12-13T00:58:26.000Z",
                  "VersionId": "PHtexPGjH2y.zBgT8LmB7wwLI2mpbz.k",
                  "ETag": "\"6805f2cfc46c0f04559748bb039d69ae\"",
                  "StorageClass": "STANDARD",
                  "Key": "HappyFace.jpg",
                  "Owner": {
                    "DisplayName": "owner-display-name",
                    "ID": "examplee7a2f25102679df27bb0ae12b3f85be6f290b936c4393484be31bebcc"
                  },
                  "IsLatest": false,
                  "Size": 3191
                }
              ]
            }
          }
```

### `ListObjects`

- Note:<br>This operation is not supported for directory buckets.<br>Returns some or all (up to 1,000) of the objects in a bucket. You can use the request parameters as selection criteria to return a subset of the objects in a bucket. A 200 OK response can contain valid or invalid XML. Be sure to design your application to parse the contents of the response and handle it appropriately.<br>Important:<br>This action has been revised. We recommend that you use the newer version, [ListObjectsV2](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectsV2.html), when developing applications. For backward compatibility, Amazon S3 continues to support `ListObjects`.<br>The following operations are related to `ListObjects`:<br>- [ListObjectsV2](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectsV2.html)<br>- [GetObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html)<br>- [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html)<br>- [CreateBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html)<br>- [ListBuckets](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListBuckets.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}` (success 200)
- CLI: `aws s3api list-objects`
- boto3: `list_objects` (client `s3`)
- IAM actions: `s3:GetObjectAcl`, `s3:ListBucket`, `s3-object-lambda:ListBucket`

Request (`ListObjectsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket containing the objects.<br>Directory buckets - When you use this operation with a directory bucket, you must use virtual-hosted-style requests in the format `Bucket-name.s3express-zone-id.region-code.amazonaws.com`. Path-style requests are not supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must follow the format `bucket-base-name--zone-id--x-s3` (for example, `amzn-s3-demo-bucket--usw2-az1--x-s3`). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the Amazon S3 User Guide.<br>Access points - When you use this action with an access point for general purpose buckets, you must provide the alias of the access point in place of the bucket name or specify the access point ARN. When you use this action with an access point for directory buckets, you must provide the access point name in place of the bucket name. When using the access point ARN, you must direct requests to the access point hostname. The access point hostname takes the form AccessPointName-AccountId.s3-accesspoint.Region.amazonaws.com. When using this action with an access point through the Amazon Web Services SDKs, you provide the access point ARN in place of the bucket name. For more information about access point ARNs, see [Using access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-access-points.html) in the Amazon S3 User Guide.<br>Note:<br>Object Lambda access points are not supported by directory buckets.<br>S3 on Outposts - When you use this action with S3 on Outposts, you must direct requests to the S3 on Outposts hostname. The S3 on Outposts hostname takes the form `AccessPointName-AccountId.outpostID.s3-outposts.Region.amazonaws.com`. When you use this action with S3 on Outposts, the destination bucket must be the Outposts access point ARN or the access point alias. For more information about S3 on Outposts, see [What is S3 on Outposts?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the Amazon S3 User Guide. |
| `Delimiter` | string | query `delimiter` | no |  | A delimiter is a character that you use to group keys.<br>`CommonPrefixes` is filtered out from results if it is not lexicographically greater than the key-marker. |
| `EncodingType` | [EncodingType](shapes-1.md#encodingtype) | query `encoding-type` | no |  |  |
| `Marker` | string | query `marker` | no |  | Marker is where you want Amazon S3 to start listing from. Amazon S3 starts listing after this specified key. Marker can be any key in the bucket. |
| `MaxKeys` | integer | query `max-keys` | no |  | Sets the maximum number of keys returned in the response. By default, the action returns up to 1,000 key names. The response might contain fewer keys but will never contain more. |
| `Prefix` | string | query `prefix` | no |  | Limits the response to keys that begin with the specified prefix. |
| `RequestPayer` | [RequestPayer](shapes-2.md#requestpayer) | header `x-amz-request-payer` | no |  | Confirms that the requester knows that she or he will be charged for the list objects request. Bucket owners need not specify this parameter in their requests. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |
| `OptionalObjectAttributes` | list<[OptionalObjectAttributes](shapes-2.md#optionalobjectattributes)> | header `x-amz-optional-object-attributes` | no |  | Specifies the optional fields that you want returned in the response. Fields that you do not specify are not returned. |

Response (`ListObjectsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IsTruncated` | boolean | body |  | A flag that indicates whether Amazon S3 returned all of the results that satisfied the search criteria. |
| `Marker` | string | body |  | Indicates where in the bucket listing begins. Marker is included in the response if it was sent with the request. |
| `NextMarker` | string | body |  | When the response is truncated (the `IsTruncated` element value in the response is `true`), you can use the key name in this field as the `marker` parameter in the subsequent request to get the next set of objects. Amazon S3 lists objects in alphabetical order.<br>Note:<br>This element is returned only if you have the `delimiter` request parameter specified. If the response does not include the `NextMarker` element and it is truncated, you can use the value of the last `Key` element in the response as the `marker` parameter in the subsequent request to get the next set of object keys. |
| `Contents` | list<[Object](shapes-2.md#object)> | body |  | Metadata about each object returned. |
| `Name` | string | body |  | The bucket name. |
| `Prefix` | string | body |  | Keys that begin with the indicated prefix. |
| `Delimiter` | string | body |  | Causes keys that contain the same string between the prefix and the first occurrence of the delimiter to be rolled up into a single result element in the `CommonPrefixes` collection. These rolled-up keys are not returned elsewhere in the response. Each rolled-up result counts as only one return against the `MaxKeys` value. |
| `MaxKeys` | integer | body |  | The maximum number of keys returned in the response body. |
| `CommonPrefixes` | list<[CommonPrefix](shapes-1.md#commonprefix)> | body |  | All of the keys (up to 1,000) rolled up in a common prefix count as a single return when calculating the number of returns.<br>A response can contain `CommonPrefixes` only if you specify a delimiter.<br>`CommonPrefixes` contains all (if there are any) keys between `Prefix` and the next occurrence of the string specified by the delimiter.<br>`CommonPrefixes` lists keys that act like subdirectories in the directory specified by `Prefix`.<br>For example, if the prefix is `notes/` and the delimiter is a slash (`/`), as in `notes/summer/july`, the common prefix is `notes/summer/`. All of the keys that roll up into a common prefix count as a single return when calculating the number of returns. |
| `EncodingType` | [EncodingType](shapes-1.md#encodingtype) | body |  | Encoding type used by Amazon S3 to encode the [object keys](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html) in the response. Responses are encoded only in UTF-8. An object key can contain any Unicode character. However, the XML 1.0 parser can't parse certain characters, such as characters with an ASCII value from 0 to 10. For characters that aren't supported in XML 1.0, you can add this parameter to request that Amazon S3 encode the keys in the response. For more information about characters to avoid in object key names, see [Object key naming guidelines](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html#object-key-guidelines).<br>Note:<br>When using the URL encoding type, non-ASCII characters that are used in an object's key name will be percent-encoded according to UTF-8 code values. For example, the object `test_file(3).png` will appear as `test_file%283%29.png`. |
| `RequestCharged` | [RequestCharged](shapes-2.md#requestcharged) | header `x-amz-request-charged` |  |  |

Errors: [`NoSuchBucket`](shapes-2.md#nosuchbucket)

Example from the model (`smithy.api#examples` of `ListObjects`, lines 39787-39821 of the model file, verbatim): To list objects in a bucket

```json
          {
            "title": "To list objects in a bucket",
            "documentation": "The following example list two objects in a bucket.",
            "input": {
              "Bucket": "examplebucket",
              "MaxKeys": 2
            },
            "output": {
              "NextMarker": "eyJNYXJrZXIiOiBudWxsLCAiYm90b190cnVuY2F0ZV9hbW91bnQiOiAyfQ==",
              "Contents": [
                {
                  "LastModified": "2014-11-21T19:40:05.000Z",
                  "ETag": "\"70ee1738b6b21e2c8a43f3a5ab0eee71\"",
                  "StorageClass": "STANDARD",
                  "Key": "example1.jpg",
                  "Owner": {
                    "DisplayName": "myname",
                    "ID": "12345example25102679df27bb0ae12b3f85be6f290b936c4393484be31bebcc"
                  },
                  "Size": 11
                },
                {
                  "LastModified": "2013-11-15T01:10:49.000Z",
                  "ETag": "\"9c8af9a76df052144598c115ef33e511\"",
                  "StorageClass": "STANDARD",
                  "Key": "example2.jpg",
                  "Owner": {
                    "DisplayName": "myname",
                    "ID": "12345example25102679df27bb0ae12b3f85be6f290b936c4393484be31bebcc"
                  },
                  "Size": 713193
                }
              ]
            }
          }
```

### `ListObjectsV2`

- Returns some or all (up to 1,000) of the objects in a bucket with each request. You can use the request parameters as selection criteria to return a subset of the objects in a bucket. A `200 OK` response can contain valid or invalid XML. Make sure to design your application to parse the contents of the response and handle it appropriately. For more information about listing objects, see [Listing object keys programmatically](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ListingKeysUsingAPIs.html) in the Amazon S3 User Guide. To get a list of your buckets, see [ListBuckets](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListBuckets.html).<br>Note:<br>- General purpose bucket - For general purpose buckets, `ListObjectsV2` doesn't return prefixes that are related only to in-progress multipart uploads.<br>- Directory buckets - For directory buckets, `ListObjectsV2` response includes the prefixes that are related only to in-progress multipart uploads.<br>- Directory buckets - For directory buckets, you must make requests for this API operation to the Zonal endpoint. These endpoints support virtual-hosted-style requests in the format `https://amzn-s3-demo-bucket.s3express-zone-id.region-code.amazonaws.com/key-name`. Path-style requests are not supported. For more information about endpoints in Availability Zones, see [Regional and Zonal endpoints for directory buckets in Availability Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/endpoint-directory-buckets-AZ.html) in the Amazon S3 User Guide. For more information about endpoints in Local Zones, see [Concepts for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html) in the Amazon S3 User Guide.<br>Permissions<br>- General purpose bucket permissions - To use this operation, you must have READ access to the bucket. You must have permission to perform the `s3:ListBucket` action. The bucket owner has this permission by default and can grant this permission to others. For more information about permissions, see [Permissions Related to Bucket Subresource Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-with-s3-actions.html#using-with-s3-actions-related-to-bucket-subresources) and [Managing Access Permissions to Your Amazon S3 Resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-access-control.html) in the Amazon S3 User Guide.<br>- Directory bucket permissions - To grant access to this API operation on a directory bucket, we recommend that you use the [`CreateSession`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateSession.html) API operation for session-based authorization. Specifically, you grant the `s3express:CreateSession` permission to the directory bucket in a bucket policy or an IAM identity-based policy. Then, you make the `CreateSession` API call on the bucket to obtain a session token. With the session token in your request header, you can make API requests to this operation. After the session token expires, you make another `CreateSession` API call to generate a new session token for use. Amazon Web Services CLI or SDKs create session and refresh the session token automatically to avoid service interruptions when a session expires. For more information about authorization, see [`CreateSession`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateSession.html).<br>Sorting order of returned objects<br>- General purpose bucket - For general purpose buckets, `ListObjectsV2` returns objects in lexicographical order based on their key names.<br>- Directory bucket - For directory buckets, `ListObjectsV2` does not return objects in lexicographical order.<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `Bucket-name.s3express-zone-id.region-code.amazonaws.com`.<br>Important:<br>This section describes the latest revision of this action. We recommend that you use this revised API operation for application development. For backward compatibility, Amazon S3 continues to support the prior version of this API operation, [ListObjects](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjects.html).<br>The following operations are related to `ListObjectsV2`:<br>- [GetObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html)<br>- [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html)<br>- [CreateBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}?list-type=2` (success 200)
- CLI: `aws s3api list-objects-v2`
- boto3: `list_objects_v2` (client `s3`)
- IAM actions: `s3:GetObjectAcl`, `s3:ListBucket`, `s3-object-lambda:ListBucket`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3express:CreateSession`
- Paginated: inputToken `ContinuationToken`, outputToken `NextContinuationToken`, pageSize `MaxKeys`

Request (`ListObjectsV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | Directory buckets - When you use this operation with a directory bucket, you must use virtual-hosted-style requests in the format `Bucket-name.s3express-zone-id.region-code.amazonaws.com`. Path-style requests are not supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must follow the format `bucket-base-name--zone-id--x-s3` (for example, `amzn-s3-demo-bucket--usw2-az1--x-s3`). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the Amazon S3 User Guide.<br>Access points - When you use this action with an access point for general purpose buckets, you must provide the alias of the access point in place of the bucket name or specify the access point ARN. When you use this action with an access point for directory buckets, you must provide the access point name in place of the bucket name. When using the access point ARN, you must direct requests to the access point hostname. The access point hostname takes the form AccessPointName-AccountId.s3-accesspoint.Region.amazonaws.com. When using this action with an access point through the Amazon Web Services SDKs, you provide the access point ARN in place of the bucket name. For more information about access point ARNs, see [Using access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-access-points.html) in the Amazon S3 User Guide.<br>Note:<br>Object Lambda access points are not supported by directory buckets.<br>S3 on Outposts - When you use this action with S3 on Outposts, you must direct requests to the S3 on Outposts hostname. The S3 on Outposts hostname takes the form `AccessPointName-AccountId.outpostID.s3-outposts.Region.amazonaws.com`. When you use this action with S3 on Outposts, the destination bucket must be the Outposts access point ARN or the access point alias. For more information about S3 on Outposts, see [What is S3 on Outposts?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the Amazon S3 User Guide. |
| `Delimiter` | string | query `delimiter` | no |  | A delimiter is a character that you use to group keys.<br>`CommonPrefixes` is filtered out from results if it is not lexicographically greater than the `StartAfter` value.<br>Note:<br>- Directory buckets - For directory buckets, `/` is the only supported delimiter.<br>- Directory buckets - When you query `ListObjectsV2` with a delimiter during in-progress multipart uploads, the `CommonPrefixes` response parameter contains the prefixes that are associated with the in-progress multipart uploads. For more information about multipart uploads, see [Multipart Upload Overview](https://docs.aws.amazon.com/AmazonS3/latest/dev/mpuoverview.html) in the Amazon S3 User Guide. |
| `EncodingType` | [EncodingType](shapes-1.md#encodingtype) | query `encoding-type` | no |  | Encoding type used by Amazon S3 to encode the [object keys](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html) in the response. Responses are encoded only in UTF-8. An object key can contain any Unicode character. However, the XML 1.0 parser can't parse certain characters, such as characters with an ASCII value from 0 to 10. For characters that aren't supported in XML 1.0, you can add this parameter to request that Amazon S3 encode the keys in the response. For more information about characters to avoid in object key names, see [Object key naming guidelines](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html#object-key-guidelines).<br>Note:<br>When using the URL encoding type, non-ASCII characters that are used in an object's key name will be percent-encoded according to UTF-8 code values. For example, the object `test_file(3).png` will appear as `test_file%283%29.png`. |
| `MaxKeys` | integer | query `max-keys` | no |  | Sets the maximum number of keys returned in the response. By default, the action returns up to 1,000 key names. The response might contain fewer keys but will never contain more. |
| `Prefix` | string | query `prefix` | no |  | Limits the response to keys that begin with the specified prefix.<br>Note:<br>Directory buckets - For directory buckets, only prefixes that end in a delimiter (`/`) are supported. |
| `ContinuationToken` | string | query `continuation-token` | no |  | `ContinuationToken` indicates to Amazon S3 that the list is being continued on this bucket with a token. `ContinuationToken` is obfuscated and is not a real key. You can use this `ContinuationToken` for pagination of the list results. |
| `FetchOwner` | boolean | query `fetch-owner` | no |  | The owner field is not present in `ListObjectsV2` by default. If you want to return the owner field with each key in the result, then set the `FetchOwner` field to `true`.<br>Note:<br>Directory buckets - For directory buckets, the bucket owner is returned as the object owner for all objects. |
| `StartAfter` | string | query `start-after` | no |  | StartAfter is where you want Amazon S3 to start listing from. Amazon S3 starts listing after this specified key. StartAfter can be any key in the bucket.<br>Note:<br>This functionality is not supported for directory buckets. |
| `RequestPayer` | [RequestPayer](shapes-2.md#requestpayer) | header `x-amz-request-payer` | no |  | Confirms that the requester knows that she or he will be charged for the list objects request in V2 style. Bucket owners need not specify this parameter in their requests.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |
| `OptionalObjectAttributes` | list<[OptionalObjectAttributes](shapes-2.md#optionalobjectattributes)> | header `x-amz-optional-object-attributes` | no |  | Specifies the optional fields that you want returned in the response. Fields that you do not specify are not returned.<br>Note:<br>This functionality is not supported for directory buckets. |

Response (`ListObjectsV2Output`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `IsTruncated` | boolean | body |  | Set to `false` if all of the results were returned. Set to `true` if more keys are available to return. If the number of results exceeds that specified by `MaxKeys`, all of the results might not be returned. |
| `Contents` | list<[Object](shapes-2.md#object)> | body |  | Metadata about each object returned. |
| `Name` | string | body |  | The bucket name. |
| `Prefix` | string | body |  | Keys that begin with the indicated prefix.<br>Note:<br>Directory buckets - For directory buckets, only prefixes that end in a delimiter (`/`) are supported. |
| `Delimiter` | string | body |  | Causes keys that contain the same string between the `prefix` and the first occurrence of the delimiter to be rolled up into a single result element in the `CommonPrefixes` collection. These rolled-up keys are not returned elsewhere in the response. Each rolled-up result counts as only one return against the `MaxKeys` value.<br>Note:<br>Directory buckets - For directory buckets, `/` is the only supported delimiter. |
| `MaxKeys` | integer | body |  | Sets the maximum number of keys returned in the response. By default, the action returns up to 1,000 key names. The response might contain fewer keys but will never contain more. |
| `CommonPrefixes` | list<[CommonPrefix](shapes-1.md#commonprefix)> | body |  | All of the keys (up to 1,000) that share the same prefix are grouped together. When counting the total numbers of returns by this API operation, this group of keys is considered as one item.<br>A response can contain `CommonPrefixes` only if you specify a delimiter.<br>`CommonPrefixes` contains all (if there are any) keys between `Prefix` and the next occurrence of the string specified by a delimiter.<br>`CommonPrefixes` lists keys that act like subdirectories in the directory specified by `Prefix`.<br>For example, if the prefix is `notes/` and the delimiter is a slash (`/`) as in `notes/summer/july`, the common prefix is `notes/summer/`. All of the keys that roll up into a common prefix count as a single return when calculating the number of returns.<br>Note:<br>- Directory buckets - For directory buckets, only prefixes that end in a delimiter (`/`) are supported.<br>- Directory buckets - When you query `ListObjectsV2` with a delimiter during in-progress multipart uploads, the `CommonPrefixes` response parameter contains the prefixes that are associated with the in-progress multipart uploads. For more information about multipart uploads, see [Multipart Upload Overview](https://docs.aws.amazon.com/AmazonS3/latest/dev/mpuoverview.html) in the Amazon S3 User Guide. |
| `EncodingType` | [EncodingType](shapes-1.md#encodingtype) | body |  | Encoding type used by Amazon S3 to encode object key names in the XML response.<br>If you specify the `encoding-type` request parameter, Amazon S3 includes this element in the response, and returns encoded key name values in the following response elements:<br>`Delimiter, Prefix, Key,` and `StartAfter`. |
| `KeyCount` | integer | body |  | `KeyCount` is the number of keys returned with this request. `KeyCount` will always be less than or equal to the `MaxKeys` field. For example, if you ask for 50 keys, your result will include 50 keys or fewer. |
| `ContinuationToken` | string | body |  | If `ContinuationToken` was sent with the request, it is included in the response. You can use the returned `ContinuationToken` for pagination of the list response. |
| `NextContinuationToken` | string | body |  | `NextContinuationToken` is sent when `isTruncated` is true, which means there are more keys in the bucket that can be listed. The next list requests to Amazon S3 can be continued with this `NextContinuationToken`. `NextContinuationToken` is obfuscated and is not a real key |
| `StartAfter` | string | body |  | If StartAfter was sent with the request, it is included in the response.<br>Note:<br>This functionality is not supported for directory buckets. |
| `RequestCharged` | [RequestCharged](shapes-2.md#requestcharged) | header `x-amz-request-charged` |  |  |

Errors: [`NoSuchBucket`](shapes-2.md#nosuchbucket)

### `ListParts`

- Lists the parts that have been uploaded for a specific multipart upload.<br>To use this operation, you must provide the `upload ID` in the request. You obtain this uploadID by sending the initiate multipart upload request through [CreateMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateMultipartUpload.html).<br>The `ListParts` request returns a maximum of 1,000 uploaded parts. The limit of 1,000 parts is also the default value. You can restrict the number of parts in a response by specifying the `max-parts` request parameter. If your multipart upload consists of more than 1,000 parts, the response returns an `IsTruncated` field with the value of `true`, and a `NextPartNumberMarker` element. To list remaining uploaded parts, in subsequent `ListParts` requests, include the `part-number-marker` query string parameter and set its value to the `NextPartNumberMarker` field value from the previous response.<br>For more information on multipart uploads, see [Uploading Objects Using Multipart Upload](https://docs.aws.amazon.com/AmazonS3/latest/dev/uploadobjusingmpu.html) in the Amazon S3 User Guide.<br>Note:<br>Directory buckets - For directory buckets, you must make requests for this API operation to the Zonal endpoint. These endpoints support virtual-hosted-style requests in the format `https://amzn-s3-demo-bucket.s3express-zone-id.region-code.amazonaws.com/key-name`. Path-style requests are not supported. For more information about endpoints in Availability Zones, see [Regional and Zonal endpoints for directory buckets in Availability Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/endpoint-directory-buckets-AZ.html) in the Amazon S3 User Guide. For more information about endpoints in Local Zones, see [Concepts for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html) in the Amazon S3 User Guide.<br>Permissions<br>- General purpose bucket permissions - For information about permissions required to use the multipart upload API, see [Multipart Upload and Permissions](https://docs.aws.amazon.com/AmazonS3/latest/dev/mpuAndPermissions.html) in the Amazon S3 User Guide.<br>If the upload was created using server-side encryption with Key Management Service (KMS) keys (SSE-KMS) or dual-layer server-side encryption with Amazon Web Services KMS keys (DSSE-KMS), you must have permission to the `kms:Decrypt` action for the `ListParts` request to succeed.<br>- Directory bucket permissions - To grant access to this API operation on a directory bucket, we recommend that you use the [`CreateSession`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateSession.html) API operation for session-based authorization. Specifically, you grant the `s3express:CreateSession` permission to the directory bucket in a bucket policy or an IAM identity-based policy. Then, you make the `CreateSession` API call on the bucket to obtain a session token. With the session token in your request header, you can make API requests to this operation. After the session token expires, you make another `CreateSession` API call to generate a new session token for use. Amazon Web Services CLI or SDKs create session and refresh the session token automatically to avoid service interruptions when a session expires. For more information about authorization, see [`CreateSession`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateSession.html).<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `Bucket-name.s3express-zone-id.region-code.amazonaws.com`.<br>The following operations are related to `ListParts`:<br>- [CreateMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateMultipartUpload.html)<br>- [UploadPart](https://docs.aws.amazon.com/AmazonS3/latest/API/API_UploadPart.html)<br>- [CompleteMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CompleteMultipartUpload.html)<br>- [AbortMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_AbortMultipartUpload.html)<br>- [GetObjectAttributes](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectAttributes.html)<br>- [ListMultipartUploads](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListMultipartUploads.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `GET /{Bucket}/{Key+}?x-id=ListParts` (success 200)
- CLI: `aws s3api list-parts`
- boto3: `list_parts` (client `s3`)
- IAM actions: `s3:ListMultipartUploadParts`, `s3-object-lambda:ListMultipartUploadParts`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `kms:Decrypt`, `s3express:CreateSession`
- Paginated: inputToken `PartNumberMarker`, outputToken `NextPartNumberMarker`, items `Parts`, pageSize `MaxParts`

Request (`ListPartsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket to which the parts are being uploaded.<br>Directory buckets - When you use this operation with a directory bucket, you must use virtual-hosted-style requests in the format `Bucket-name.s3express-zone-id.region-code.amazonaws.com`. Path-style requests are not supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must follow the format `bucket-base-name--zone-id--x-s3` (for example, `amzn-s3-demo-bucket--usw2-az1--x-s3`). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the Amazon S3 User Guide.<br>Access points - When you use this action with an access point for general purpose buckets, you must provide the alias of the access point in place of the bucket name or specify the access point ARN. When you use this action with an access point for directory buckets, you must provide the access point name in place of the bucket name. When using the access point ARN, you must direct requests to the access point hostname. The access point hostname takes the form AccessPointName-AccountId.s3-accesspoint.Region.amazonaws.com. When using this action with an access point through the Amazon Web Services SDKs, you provide the access point ARN in place of the bucket name. For more information about access point ARNs, see [Using access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-access-points.html) in the Amazon S3 User Guide.<br>Note:<br>Object Lambda access points are not supported by directory buckets.<br>S3 on Outposts - When you use this action with S3 on Outposts, you must direct requests to the S3 on Outposts hostname. The S3 on Outposts hostname takes the form `AccessPointName-AccountId.outpostID.s3-outposts.Region.amazonaws.com`. When you use this action with S3 on Outposts, the destination bucket must be the Outposts access point ARN or the access point alias. For more information about S3 on Outposts, see [What is S3 on Outposts?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the Amazon S3 User Guide. |
| `Key` | string | uri | yes | length 1.. | Object key for which the multipart upload was initiated. |
| `MaxParts` | integer | query `max-parts` | no |  | Sets the maximum number of parts to return. |
| `PartNumberMarker` | string | query `part-number-marker` | no |  | Specifies the part after which listing should begin. Only parts with higher part numbers will be listed. |
| `UploadId` | string | query `uploadId` | yes |  | Upload ID identifying the multipart upload whose parts are being listed. |
| `RequestPayer` | [RequestPayer](shapes-2.md#requestpayer) | header `x-amz-request-payer` | no |  |  |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |
| `SSECustomerAlgorithm` | string | header `x-amz-server-side-encryption-customer-algorithm` | no |  | The server-side encryption (SSE) algorithm used to encrypt the object. This parameter is needed only when the object was created using a checksum algorithm. For more information, see [Protecting data using SSE-C keys](https://docs.aws.amazon.com/AmazonS3/latest/dev/ServerSideEncryptionCustomerKeys.html) in the Amazon S3 User Guide.<br>Note:<br>This functionality is not supported for directory buckets. |
| `SSECustomerKey` | string | header `x-amz-server-side-encryption-customer-key` | no | sensitive | The server-side encryption (SSE) customer managed key. This parameter is needed only when the object was created using a checksum algorithm. For more information, see [Protecting data using SSE-C keys](https://docs.aws.amazon.com/AmazonS3/latest/dev/ServerSideEncryptionCustomerKeys.html) in the Amazon S3 User Guide.<br>Note:<br>This functionality is not supported for directory buckets. |
| `SSECustomerKeyMD5` | string | header `x-amz-server-side-encryption-customer-key-MD5` | no |  | The MD5 server-side encryption (SSE) customer managed key. This parameter is needed only when the object was created using a checksum algorithm. For more information, see [Protecting data using SSE-C keys](https://docs.aws.amazon.com/AmazonS3/latest/dev/ServerSideEncryptionCustomerKeys.html) in the Amazon S3 User Guide.<br>Note:<br>This functionality is not supported for directory buckets. |

Response (`ListPartsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AbortDate` | timestamp | header `x-amz-abort-date` |  | If the bucket has a lifecycle rule configured with an action to abort incomplete multipart uploads and the prefix in the lifecycle rule matches the object name in the request, then the response includes this header indicating when the initiated multipart upload will become eligible for abort operation. For more information, see [Aborting Incomplete Multipart Uploads Using a Bucket Lifecycle Configuration](https://docs.aws.amazon.com/AmazonS3/latest/dev/mpuoverview.html#mpu-abort-incomplete-mpu-lifecycle-config).<br>The response will also include the `x-amz-abort-rule-id` header that will provide the ID of the lifecycle configuration rule that defines this action.<br>Note:<br>This functionality is not supported for directory buckets. |
| `AbortRuleId` | string | header `x-amz-abort-rule-id` |  | This header is returned along with the `x-amz-abort-date` header. It identifies applicable lifecycle configuration rule that defines the action to abort incomplete multipart uploads.<br>Note:<br>This functionality is not supported for directory buckets. |
| `Bucket` | string | body |  | The name of the bucket to which the multipart upload was initiated. Does not return the access point ARN or access point alias if used. |
| `Key` | string | body | length 1.. | Object key for which the multipart upload was initiated. |
| `UploadId` | string | body |  | Upload ID identifying the multipart upload whose parts are being listed. |
| `PartNumberMarker` | string | body |  | Specifies the part after which listing should begin. Only parts with higher part numbers will be listed. |
| `NextPartNumberMarker` | string | body |  | When a list is truncated, this element specifies the last part in the list, as well as the value to use for the `part-number-marker` request parameter in a subsequent request. |
| `MaxParts` | integer | body |  | Maximum number of parts that were allowed in the response. |
| `IsTruncated` | boolean | body |  | Indicates whether the returned list of parts is truncated. A true value indicates that the list was truncated. A list can be truncated if the number of parts exceeds the limit returned in the MaxParts element. |
| `Parts` | list<[Part](shapes-2.md#part)> | body |  | Container for elements related to a particular part. A response can contain zero or more `Part` elements. |
| `Initiator` | [Initiator](shapes-1.md#initiator) | body |  | Container element that identifies who initiated the multipart upload. If the initiator is an Amazon Web Services account, this element provides the same information as the `Owner` element. If the initiator is an IAM User, this element provides the user ARN. |
| `Owner` | [Owner](shapes-2.md#owner) | body |  | Container element that identifies the object owner, after the object is created. If multipart upload is initiated by an IAM user, this element provides the parent account ID.<br>Note:<br>Directory buckets - The bucket owner is returned as the object owner for all the parts. |
| `StorageClass` | [StorageClass](shapes-2.md#storageclass) | body |  | The class of storage used to store the uploaded object.<br>Note:<br>Directory buckets - Directory buckets only support `EXPRESS_ONEZONE` (the S3 Express One Zone storage class) in Availability Zones and `ONEZONE_IA` (the S3 One Zone-Infrequent Access storage class) in Dedicated Local Zones. |
| `RequestCharged` | [RequestCharged](shapes-2.md#requestcharged) | header `x-amz-request-charged` |  |  |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | body |  | The algorithm that was used to create a checksum of the object. |
| `ChecksumType` | [ChecksumType](shapes-1.md#checksumtype) | body |  | The checksum type, which determines how part-level checksums are combined to create an object-level checksum for multipart objects. You can use this header response to verify that the checksum type that is received is the same checksum type that was specified in `CreateMultipartUpload` request. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `VersionId` | string | header `x-amz-version-id` |  | Version ID of the object.<br>Returns the Version ID of the object for the listed parts, if bucket versioning is enabled.<br>Note:<br>This functionality is not supported for directory buckets. |

Example from the model (`smithy.api#examples` of `ListParts`, lines 40237-40270 of the model file, verbatim): To list parts of a multipart upload.

```json
          {
            "title": "To list parts of a multipart upload.",
            "documentation": "The following example lists parts uploaded for a specific multipart upload.",
            "input": {
              "Bucket": "examplebucket",
              "Key": "bigobject",
              "UploadId": "example7YPBOJuoFiQ9cz4P3Pe6FIZwO4f7wN93uHsNBEw97pl5eNwzExg0LAT2dUN91cOmrEQHDsP3WA60CEg--"
            },
            "output": {
              "Owner": {
                "DisplayName": "owner-display-name",
                "ID": "examplee7a2f25102679df27bb0ae12b3f85be6f290b936c4393484be31bebcc"
              },
              "Initiator": {
                "DisplayName": "owner-display-name",
                "ID": "examplee7a2f25102679df27bb0ae12b3f85be6f290b936c4393484be31bebcc"
              },
              "Parts": [
                {
                  "LastModified": "2016-12-16T00:11:42.000Z",
                  "PartNumber": 1,
                  "ETag": "\"d8c2eafd90c266e19ab9dcacc479f8af\"",
                  "Size": 26246026
                },
                {
                  "LastModified": "2016-12-16T00:15:01.000Z",
                  "PartNumber": 2,
                  "ETag": "\"d8c2eafd90c266e19ab9dcacc479f8af\"",
                  "Size": 26246026
                }
              ],
              "StorageClass": "STANDARD"
            }
          }
```

### `PutBucketAbac`

- Sets the attribute-based access control (ABAC) property of the general purpose bucket. You must have `s3:PutBucketABAC` permission to perform this action. When you enable ABAC, you can use tags for access control on your buckets. Additionally, when ABAC is enabled, you must use the [TagResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_TagResource.html) and [UntagResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_UntagResource.html) actions to manage tags on your buckets. You can nolonger use the [PutBucketTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketTagging.html) and [DeleteBucketTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketTagging.html) actions to tag your bucket. For more information, see [Enabling ABAC in general purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/buckets-tagging-enable-abac.html).
- HTTP: `PUT /{Bucket}?abac` (success 200)
- CLI: `aws s3api put-bucket-abac`
- boto3: `put_bucket_abac` (client `s3`)
- IAM actions: `s3:PutBucketAbac`

Request (`PutBucketAbacRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the general purpose bucket. |
| `ContentMD5` | string | header `Content-MD5` | no |  | The MD5 hash of the `PutBucketAbac` request body.<br>For requests made using the Amazon Web Services Command Line Interface (CLI) or Amazon Web Services SDKs, this field is calculated automatically. |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | header `x-amz-sdk-checksum-algorithm` | no |  | Indicates the algorithm that you want Amazon S3 to use to create the checksum. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The Amazon Web Services account ID of the general purpose bucket's owner. |
| `AbacStatus` | [AbacStatus](shapes-1.md#abacstatus) | payload | yes |  | The ABAC status of the general purpose bucket. When ABAC is enabled for the general purpose bucket, you can use tags to manage access to the general purpose buckets as well as for cost tracking purposes. When ABAC is disabled for the general purpose buckets, you can only use tags for cost tracking purposes. For more information, see [Using tags with S3 general purpose buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/buckets-tagging.html). |

Response: none

### `PutBucketAccelerateConfiguration`

- Note:<br>This operation is not supported for directory buckets.<br>Sets the accelerate configuration of an existing bucket. Amazon S3 Transfer Acceleration is a bucket-level feature that enables you to perform faster data transfers to Amazon S3.<br>To use this operation, you must have permission to perform the `s3:PutAccelerateConfiguration` action. The bucket owner has this permission by default. The bucket owner can grant this permission to others. For more information about permissions, see [Permissions Related to Bucket Subresource Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-with-s3-actions.html#using-with-s3-actions-related-to-bucket-subresources) and [Managing Access Permissions to Your Amazon S3 Resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-access-control.html).<br>The Transfer Acceleration state of a bucket can be set to one of the following two values:<br>- Enabled – Enables accelerated data transfers to the bucket.<br>- Suspended – Disables accelerated data transfers to the bucket.<br>The [GetBucketAccelerateConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketAccelerateConfiguration.html) action returns the transfer acceleration state of a bucket.<br>After setting the Transfer Acceleration state of a bucket to Enabled, it might take up to thirty minutes before the data transfer rates to the bucket increase.<br>The name of the bucket used for Transfer Acceleration must be DNS-compliant and must not contain periods (".").<br>For more information about transfer acceleration, see [Transfer Acceleration](https://docs.aws.amazon.com/AmazonS3/latest/dev/transfer-acceleration.html).<br>The following operations are related to `PutBucketAccelerateConfiguration`:<br>- [GetBucketAccelerateConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketAccelerateConfiguration.html)<br>- [CreateBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `PUT /{Bucket}?accelerate` (success 200)
- CLI: `aws s3api put-bucket-accelerate-configuration`
- boto3: `put_bucket_accelerate_configuration` (client `s3`)
- IAM actions: `s3:PutAccelerateConfiguration`

Request (`PutBucketAccelerateConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket for which the accelerate configuration is set. |
| `AccelerateConfiguration` | [AccelerateConfiguration](shapes-1.md#accelerateconfiguration) | payload | yes |  | Container for setting the transfer acceleration state. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | header `x-amz-sdk-checksum-algorithm` | no |  | Indicates the algorithm used to create the checksum for the request when you use the SDK. This header will not provide any additional functionality if you don't use the SDK. When you send this header, there must be a corresponding `x-amz-checksum` or `x-amz-trailer` header sent. Otherwise, Amazon S3 fails the request with the HTTP status code `400 Bad Request`. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide.<br>If you provide an individual checksum, Amazon S3 ignores any provided `ChecksumAlgorithm` parameter. |

Response: none

### `PutBucketAcl`

- Important:<br>End of support notice: As of October 1, 2025, Amazon S3 has discontinued support for Email Grantee Access Control Lists (ACLs). If you attempt to use an Email Grantee ACL in a request after October 1, 2025, the request will receive an `HTTP 405` (Method Not Allowed) error.<br>This change affects the following Amazon Web Services Regions: US East (N. Virginia), US West (N. California), US West (Oregon), Asia Pacific (Singapore), Asia Pacific (Sydney), Asia Pacific (Tokyo), Europe (Ireland), and South America (São Paulo).<br>Note:<br>This operation is not supported for directory buckets.<br>Sets the permissions on an existing bucket using access control lists (ACL). For more information, see [Using ACLs](https://docs.aws.amazon.com/AmazonS3/latest/dev/S3_ACLs_UsingACLs.html). To set the ACL of a bucket, you must have the `WRITE_ACP` permission.<br>You can use one of the following two ways to set a bucket's permissions:<br>- Specify the ACL in the request body<br>- Specify permissions using request headers<br>Note:<br>You cannot specify access permission using both the body and the request headers.<br>Depending on your application needs, you may choose to set the ACL on a bucket using either the request body or the headers. For example, if you have an existing application that updates a bucket ACL using the request body, then you can continue to use that approach.<br>Important:<br>If your bucket uses the bucket owner enforced setting for S3 Object Ownership, ACLs are disabled and no longer affect permissions. You must use policies to grant access to your bucket and the objects in it. Requests to set ACLs or update ACLs fail and return the `AccessControlListNotSupported` error code. Requests to read ACLs are still supported. For more information, see [Controlling object ownership](https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html) in the Amazon S3 User Guide.<br>Permissions<br>You can set access permissions by using one of the following methods:<br>- Specify a canned ACL with the `x-amz-acl` request header. Amazon S3 supports a set of predefined ACLs, known as canned ACLs. Each canned ACL has a predefined set of grantees and permissions. Specify the canned ACL name as the value of `x-amz-acl`. If you use this header, you cannot use other access control-specific headers in your request. For more information, see [Canned ACL](https://docs.aws.amazon.com/AmazonS3/latest/dev/acl-overview.html#CannedACL).<br>- Specify access permissions explicitly with the `x-amz-grant-read`, `x-amz-grant-read-acp`, `x-amz-grant-write-acp`, and `x-amz-grant-full-control` headers. When using these headers, you specify explicit access permissions and grantees (Amazon Web Services accounts or Amazon S3 groups) who will receive the permission. If you use these ACL-specific headers, you cannot use the `x-amz-acl` header to set a canned ACL. These parameters map to the set of permissions that Amazon S3 supports in an ACL. For more information, see [Access Control List (ACL) Overview](https://docs.aws.amazon.com/AmazonS3/latest/dev/acl-overview.html).<br>You specify each grantee as a type=value pair, where the type is one of the following:<br>- `id` – if the value specified is the canonical user ID of an Amazon Web Services account<br>- `uri` – if you are granting permissions to a predefined group<br>- `emailAddress` – if the value specified is the email address of an Amazon Web Services account<br>Note:<br>Using email addresses to specify a grantee is only supported in the following Amazon Web Services Regions:<br>- US East (N. Virginia)<br>- US West (N. California)<br>- US West (Oregon)<br>- Asia Pacific (Singapore)<br>- Asia Pacific (Sydney)<br>- Asia Pacific (Tokyo)<br>- Europe (Ireland)<br>- South America (São Paulo)<br>For a list of all the Amazon S3 supported Regions and endpoints, see [Regions and Endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html#s3_region) in the Amazon Web Services General Reference.<br>For example, the following `x-amz-grant-write` header grants create, overwrite, and delete objects permission to LogDelivery group predefined by Amazon S3 and two Amazon Web Services accounts identified by their email addresses.<br>`x-amz-grant-write: uri="http://acs.amazonaws.com/groups/s3/LogDelivery", id="111122223333", id="555566667777"`<br>You can use either a canned ACL or specify access permissions explicitly. You cannot do both.<br>Grantee Values<br>You can specify the person (grantee) to whom you're assigning access rights (using request elements) in the following ways. For examples of how to specify these grantee values in JSON format, see the Amazon Web Services CLI example in [Enabling Amazon S3 server access logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html) in the Amazon S3 User Guide.<br>- By the person's ID:<br>`<Grantee xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:type="CanonicalUser"><ID><>ID<></ID><DisplayName><>GranteesEmail<></DisplayName> </Grantee>`<br>DisplayName is optional and ignored in the request<br>- By URI:<br>`<Grantee xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:type="Group"><URI><>http://acs.amazonaws.com/groups/global/AuthenticatedUsers<></URI></Grantee>`<br>- By Email address:<br>`<Grantee xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:type="AmazonCustomerByEmail"><EmailAddress><>Grantees@email.com<></EmailAddress>&</Grantee>`<br>The grantee is resolved to the CanonicalUser and, in a response to a GET Object acl request, appears as the CanonicalUser.<br>Note:<br>Using email addresses to specify a grantee is only supported in the following Amazon Web Services Regions:<br>- US East (N. Virginia)<br>- US West (N. California)<br>- US West (Oregon)<br>- Asia Pacific (Singapore)<br>- Asia Pacific (Sydney)<br>- Asia Pacific (Tokyo)<br>- Europe (Ireland)<br>- South America (São Paulo)<br>For a list of all the Amazon S3 supported Regions and endpoints, see [Regions and Endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html#s3_region) in the Amazon Web Services General Reference.<br>The following operations are related to `PutBucketAcl`:<br>- [CreateBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html)<br>- [DeleteBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucket.html)<br>- [GetObjectAcl](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectAcl.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `PUT /{Bucket}?acl` (success 200)
- CLI: `aws s3api put-bucket-acl`
- boto3: `put_bucket_acl` (client `s3`)
- IAM actions: `s3:PutBucketAcl`

Request (`PutBucketAclRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ACL` | [BucketCannedACL](shapes-1.md#bucketcannedacl) | header `x-amz-acl` | no |  | The canned ACL to apply to the bucket. |
| `AccessControlPolicy` | [AccessControlPolicy](shapes-1.md#accesscontrolpolicy) | payload | no |  | Contains the elements that set the ACL permissions for an object per grantee. |
| `Bucket` | string | uri | yes |  | The bucket to which to apply the ACL. |
| `ContentMD5` | string | header `Content-MD5` | no |  | The Base64 encoded 128-bit `MD5` digest of the data. This header must be used as a message integrity check to verify that the request body was not corrupted in transit. For more information, go to [RFC 1864.](http://www.ietf.org/rfc/rfc1864.txt)<br>For requests made using the Amazon Web Services Command Line Interface (CLI) or Amazon Web Services SDKs, this field is calculated automatically. |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | header `x-amz-sdk-checksum-algorithm` | no |  | Indicates the algorithm used to create the checksum for the request when you use the SDK. This header will not provide any additional functionality if you don't use the SDK. When you send this header, there must be a corresponding `x-amz-checksum` or `x-amz-trailer` header sent. Otherwise, Amazon S3 fails the request with the HTTP status code `400 Bad Request`. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide.<br>If you provide an individual checksum, Amazon S3 ignores any provided `ChecksumAlgorithm` parameter. |
| `GrantFullControl` | string | header `x-amz-grant-full-control` | no |  | Allows grantee the read, write, read ACP, and write ACP permissions on the bucket. |
| `GrantRead` | string | header `x-amz-grant-read` | no |  | Allows grantee to list the objects in the bucket. |
| `GrantReadACP` | string | header `x-amz-grant-read-acp` | no |  | Allows grantee to read the bucket ACL. |
| `GrantWrite` | string | header `x-amz-grant-write` | no |  | Allows grantee to create new objects in the bucket.<br>For the bucket and object owners of existing objects, also allows deletions and overwrites of those objects. |
| `GrantWriteACP` | string | header `x-amz-grant-write-acp` | no |  | Allows grantee to write the ACL for the applicable bucket. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response: none

Example from the model (`smithy.api#examples` of `PutBucketAcl`, lines 42552-42560 of the model file, verbatim): Put bucket acl

```json
          {
            "title": "Put bucket acl",
            "documentation": "The following example replaces existing ACL on a bucket. The ACL grants the bucket owner (specified using the owner ID) and write permission to the LogDelivery group. Because this is a replace operation, you must specify all the grants in your request. To incrementally add or remove ACL grants, you might use the console.",
            "input": {
              "Bucket": "examplebucket",
              "GrantFullControl": "id=examplee7a2f25102679df27bb0ae12b3f85be6f290b936c4393484",
              "GrantWrite": "uri=http://acs.amazonaws.com/groups/s3/LogDelivery"
            }
          }
```

### `PutBucketAnalyticsConfiguration`

- Note:<br>This operation is not supported for directory buckets.<br>Sets an analytics configuration for the bucket (specified by the analytics configuration ID). You can have up to 1,000 analytics configurations per bucket.<br>You can choose to have storage class analysis export analysis reports sent to a comma-separated values (CSV) flat file. See the `DataExport` request element. Reports are updated daily and are based on the object filters that you configure. When selecting data export, you specify a destination bucket and an optional destination prefix where the file is written. You can export the data to a destination bucket in a different account. However, the destination bucket must be in the same Region as the bucket that you are making the PUT analytics configuration to. For more information, see [Amazon S3 Analytics – Storage Class Analysis](https://docs.aws.amazon.com/AmazonS3/latest/dev/analytics-storage-class.html).<br>Important:<br>You must create a bucket policy on the destination bucket where the exported file is written to grant permissions to Amazon S3 to write objects to the bucket. For an example policy, see [Granting Permissions for Amazon S3 Inventory and Storage Class Analysis](https://docs.aws.amazon.com/AmazonS3/latest/dev/example-bucket-policies.html#example-bucket-policies-use-case-9).<br>To use this operation, you must have permissions to perform the `s3:PutAnalyticsConfiguration` action. The bucket owner has this permission by default. The bucket owner can grant this permission to others. For more information about permissions, see [Permissions Related to Bucket Subresource Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-with-s3-actions.html#using-with-s3-actions-related-to-bucket-subresources) and [Managing Access Permissions to Your Amazon S3 Resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-access-control.html).<br>`PutBucketAnalyticsConfiguration` has the following special errors:<br>- HTTP Error: HTTP 400 Bad Request<br>- Code: InvalidArgument<br>- Cause: Invalid argument.<br>- HTTP Error: HTTP 400 Bad Request<br>- Code: TooManyConfigurations<br>- Cause: You are attempting to create a new configuration but have already reached the 1,000-configuration limit.<br>- HTTP Error: HTTP 403 Forbidden<br>- Code: AccessDenied<br>- Cause: You are not the owner of the specified bucket, or you do not have the s3:PutAnalyticsConfiguration bucket permission to set the configuration on the bucket.<br>The following operations are related to `PutBucketAnalyticsConfiguration`:<br>- [GetBucketAnalyticsConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketAnalyticsConfiguration.html)<br>- [DeleteBucketAnalyticsConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketAnalyticsConfiguration.html)<br>- [ListBucketAnalyticsConfigurations](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListBucketAnalyticsConfigurations.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `PUT /{Bucket}?analytics` (success 200)
- CLI: `aws s3api put-bucket-analytics-configuration`
- boto3: `put_bucket_analytics_configuration` (client `s3`)
- IAM actions: `s3:PutAnalyticsConfiguration`

Request (`PutBucketAnalyticsConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket to which an analytics configuration is stored. |
| `Id` | string | query `id` | yes |  | The ID that identifies the analytics configuration. |
| `AnalyticsConfiguration` | [AnalyticsConfiguration](shapes-1.md#analyticsconfiguration) | payload | yes |  | The configuration and any analyses for the analytics filter. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response: none

### `PutBucketCors`

- Note:<br>This operation is not supported for directory buckets.<br>Sets the `cors` configuration for your bucket. If the configuration exists, Amazon S3 replaces it.<br>To use this operation, you must be allowed to perform the `s3:PutBucketCORS` action. By default, the bucket owner has this permission and can grant it to others.<br>You set this configuration on a bucket so that the bucket can service cross-origin requests. For example, you might want to enable a request whose origin is `http://www.example.com` to access your Amazon S3 bucket at `my.example.bucket.com` by using the browser's `XMLHttpRequest` capability.<br>To enable cross-origin resource sharing (CORS) on a bucket, you add the `cors` subresource to the bucket. The `cors` subresource is an XML document in which you configure rules that identify origins and the HTTP methods that can be executed on your bucket. The document is limited to 64 KB in size.<br>When Amazon S3 receives a cross-origin request (or a pre-flight OPTIONS request) against a bucket, it evaluates the `cors` configuration on the bucket and uses the first `CORSRule` rule that matches the incoming browser request to enable a cross-origin request. For a rule to match, the following conditions must be met:<br>- The request's `Origin` header must match `AllowedOrigin` elements.<br>- The request method (for example, GET, PUT, HEAD, and so on) or the `Access-Control-Request-Method` header in case of a pre-flight `OPTIONS` request must be one of the `AllowedMethod` elements.<br>- Every header specified in the `Access-Control-Request-Headers` request header of a pre-flight request must match an `AllowedHeader` element.<br>For more information about CORS, go to [Enabling Cross-Origin Resource Sharing](https://docs.aws.amazon.com/AmazonS3/latest/dev/cors.html) in the Amazon S3 User Guide.<br>The following operations are related to `PutBucketCors`:<br>- [GetBucketCors](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketCors.html)<br>- [DeleteBucketCors](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketCors.html)<br>- [RESTOPTIONSobject](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTOPTIONSobject.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `PUT /{Bucket}?cors` (success 200)
- CLI: `aws s3api put-bucket-cors`
- boto3: `put_bucket_cors` (client `s3`)
- IAM actions: `s3:PutBucketCORS`

Request (`PutBucketCorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | Specifies the bucket impacted by the `cors`configuration. |
| `CORSConfiguration` | [CORSConfiguration](shapes-1.md#corsconfiguration) | payload | yes |  | Describes the cross-origin access configuration for objects in an Amazon S3 bucket. For more information, see [Enabling Cross-Origin Resource Sharing](https://docs.aws.amazon.com/AmazonS3/latest/dev/cors.html) in the Amazon S3 User Guide. |
| `ContentMD5` | string | header `Content-MD5` | no |  | The Base64 encoded 128-bit `MD5` digest of the data. This header must be used as a message integrity check to verify that the request body was not corrupted in transit. For more information, go to [RFC 1864.](http://www.ietf.org/rfc/rfc1864.txt)<br>For requests made using the Amazon Web Services Command Line Interface (CLI) or Amazon Web Services SDKs, this field is calculated automatically. |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | header `x-amz-sdk-checksum-algorithm` | no |  | Indicates the algorithm used to create the checksum for the request when you use the SDK. This header will not provide any additional functionality if you don't use the SDK. When you send this header, there must be a corresponding `x-amz-checksum` or `x-amz-trailer` header sent. Otherwise, Amazon S3 fails the request with the HTTP status code `400 Bad Request`. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide.<br>If you provide an individual checksum, Amazon S3 ignores any provided `ChecksumAlgorithm` parameter. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response: none

Example from the model (`smithy.api#examples` of `PutBucketCors`, lines 42744-42784 of the model file, verbatim): To set cors configuration on a bucket.

```json
          {
            "title": "To set cors configuration on a bucket.",
            "documentation": "The following example enables PUT, POST, and DELETE requests from www.example.com, and enables GET requests from any domain.",
            "input": {
              "Bucket": "",
              "CORSConfiguration": {
                "CORSRules": [
                  {
                    "AllowedOrigins": [
                      "http://www.example.com"
                    ],
                    "AllowedHeaders": [
                      "*"
                    ],
                    "AllowedMethods": [
                      "PUT",
                      "POST",
                      "DELETE"
                    ],
                    "MaxAgeSeconds": 3000,
                    "ExposeHeaders": [
                      "x-amz-server-side-encryption"
                    ]
                  },
                  {
                    "AllowedOrigins": [
                      "*"
                    ],
                    "AllowedHeaders": [
                      "Authorization"
                    ],
                    "AllowedMethods": [
                      "GET"
                    ],
                    "MaxAgeSeconds": 3000
                  }
                ]
              },
              "ContentMD5": ""
            }
          }
```

### `PutBucketDefaultStorageClass`

- Note:<br>This operation is not supported for directory buckets.<br>Sets the default storage class of the general purpose bucket. Amazon S3 uses the default storage class for new objects that you write to the bucket without the `x-amz-storage-class` request header. A storage class that you specify on the write request takes precedence over the bucket default. For more information, see [Setting the default storage class for a bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-default-storage-class.html) in the Amazon S3 User Guide.<br>Changing the default storage class applies only to objects that you write after you change it. Amazon S3 doesn't change the storage class of objects that are already in the bucket. There is no operation to delete the default storage class. To revert the bucket to its original default, set the storage class to `STANDARD`.<br>To use this operation, you must have the `s3:PutBucketDefaultStorageClass` permission.<br>The following operations are related to `PutBucketDefaultStorageClass`:<br>- [GetBucketDefaultStorageClass](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketDefaultStorageClass.html)<br>- [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html)<br>- [CopyObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CopyObject.html)<br>- [CreateMultipartUpload](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateMultipartUpload.html)
- HTTP: `PUT /{Bucket}?default-storage-class` (success 200)
- CLI: `aws s3api put-bucket-default-storage-class`
- boto3: `put_bucket_default_storage_class` (client `s3`)
- IAM actions: `s3:PutBucketDefaultStorageClass`

Request (`PutBucketDefaultStorageClassRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the general purpose bucket. |
| `ContentMD5` | string | header `Content-MD5` | no |  | The MD5 hash of the `PutBucketDefaultStorageClass` request body.<br>For requests made using the Amazon Web Services Command Line Interface (CLI) or Amazon Web Services SDKs, this field is calculated automatically. |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | header `x-amz-sdk-checksum-algorithm` | no |  | Indicates the algorithm that you want Amazon S3 to use to create the checksum. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The Amazon Web Services account ID of the general purpose bucket's owner. |
| `DefaultStorageClassConfiguration` | [DefaultStorageClassConfiguration](shapes-1.md#defaultstorageclassconfiguration) | payload | yes |  | The configuration that specifies the default storage class of the general purpose bucket. |

Response: none

### `PutBucketEncryption`

- This operation configures default encryption and Amazon S3 Bucket Keys for an existing bucket. You can also [block encryption types](https://docs.aws.amazon.com/AmazonS3/latest/API/API_BlockedEncryptionTypes.html) using this operation.<br>Note:<br>Directory buckets - For directory buckets, you must make requests for this API operation to the Regional endpoint. These endpoints support path-style requests in the format `https://s3express-control.region-code.amazonaws.com/bucket-name`. Virtual-hosted-style requests aren't supported. For more information about endpoints in Availability Zones, see [Regional and Zonal endpoints for directory buckets in Availability Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/endpoint-directory-buckets-AZ.html) in the Amazon S3 User Guide. For more information about endpoints in Local Zones, see [Concepts for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html) in the Amazon S3 User Guide.<br>By default, all buckets have a default encryption configuration that uses server-side encryption with Amazon S3 managed keys (SSE-S3).<br>Note:<br>- General purpose buckets<br>- You can optionally configure default encryption for a bucket by using server-side encryption with Key Management Service (KMS) keys (SSE-KMS) or dual-layer server-side encryption with Amazon Web Services KMS keys (DSSE-KMS). If you specify default encryption by using SSE-KMS, you can also configure [Amazon S3 Bucket Keys](https://docs.aws.amazon.com/AmazonS3/latest/dev/bucket-key.html). For information about the bucket default encryption feature, see [Amazon S3 Bucket Default Encryption](https://docs.aws.amazon.com/AmazonS3/latest/dev/bucket-encryption.html) in the Amazon S3 User Guide.<br>- If you use PutBucketEncryption to set your [default bucket encryption](https://docs.aws.amazon.com/AmazonS3/latest/dev/bucket-encryption.html) to SSE-KMS, you should verify that your KMS key ID is correct. Amazon S3 doesn't validate the KMS key ID provided in PutBucketEncryption requests.<br>- Directory buckets - You can optionally configure default encryption for a bucket by using server-side encryption with Key Management Service (KMS) keys (SSE-KMS).<br>- We recommend that the bucket's default encryption uses the desired encryption configuration and you don't override the bucket default encryption in your `CreateSession` requests or `PUT` object requests. Then, new objects are automatically encrypted with the desired encryption settings. For more information about the encryption overriding behaviors in directory buckets, see [Specifying server-side encryption with KMS for new object uploads](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-specifying-kms-encryption.html).<br>- Your SSE-KMS configuration can only support 1 [customer managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-cmk) per directory bucket's lifetime. The [Amazon Web Services managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-cmk) (`aws/s3`) isn't supported.<br>- S3 Bucket Keys are always enabled for `GET` and `PUT` operations in a directory bucket and can’t be disabled. S3 Bucket Keys aren't supported, when you copy SSE-KMS encrypted objects from general purpose buckets to directory buckets, from directory buckets to general purpose buckets, or between directory buckets, through [CopyObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CopyObject.html), [UploadPartCopy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_UploadPartCopy.html), [the Copy operation in Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-Batch-Ops), or [the import jobs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/create-import-job). In this case, Amazon S3 makes a call to KMS every time a copy request is made for a KMS-encrypted object.<br>- When you specify an [KMS customer managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-cmk) for encryption in your directory bucket, only use the key ID or key ARN. The key alias format of the KMS key isn't supported.<br>- For directory buckets, if you use PutBucketEncryption to set your [default bucket encryption](https://docs.aws.amazon.com/AmazonS3/latest/dev/bucket-encryption.html) to SSE-KMS, Amazon S3 validates the KMS key ID provided in PutBucketEncryption requests.<br>Important:<br>If you're specifying a customer managed KMS key, we recommend using a fully qualified KMS key ARN. If you use a KMS key alias instead, then KMS resolves the key within the requester’s account. This behavior can result in data that's encrypted with a KMS key that belongs to the requester, and not the bucket owner.<br>Also, this action requires Amazon Web Services Signature Version 4. For more information, see [Authenticating Requests (Amazon Web Services Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/API/sig-v4-authenticating-requests.html).<br>Permissions<br>- General purpose bucket permissions - The `s3:PutEncryptionConfiguration` permission is required in a policy. The bucket owner has this permission by default. The bucket owner can grant this permission to others. For more information about permissions, see [Permissions Related to Bucket Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-with-s3-actions.html#using-with-s3-actions-related-to-bucket-subresources) and [Managing Access Permissions to Your Amazon S3 Resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-access-control.html) in the Amazon S3 User Guide.<br>- Directory bucket permissions - To grant access to this API operation, you must have the `s3express:PutEncryptionConfiguration` permission in an IAM identity-based policy instead of a bucket policy. Cross-account access to this API operation isn't supported. This operation can only be performed by the Amazon Web Services account that owns the resource. For more information about directory bucket policies and permissions, see [Amazon Web Services Identity and Access Management (IAM) for S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html) in the Amazon S3 User Guide.<br>To set a directory bucket default encryption with SSE-KMS, you must also have the `kms:GenerateDataKey` and the `kms:Decrypt` permissions in IAM identity-based policies and KMS key policies for the target KMS key.<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `s3express-control.region-code.amazonaws.com`.<br>The following operations are related to `PutBucketEncryption`:<br>- [GetBucketEncryption](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketEncryption.html)<br>- [DeleteBucketEncryption](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketEncryption.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `PUT /{Bucket}?encryption` (success 200)
- CLI: `aws s3api put-bucket-encryption`
- boto3: `put_bucket_encryption` (client `s3`)
- IAM actions: `s3:PutEncryptionConfiguration`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3express:PutEncryptionConfiguration`, `kms:GenerateDataKey`, `kms:Decrypt`

Request (`PutBucketEncryptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | Specifies default encryption for a bucket using server-side encryption with different key options.<br>Directory buckets - When you use this operation with a directory bucket, you must use path-style requests in the format `https://s3express-control.region-code.amazonaws.com/bucket-name`. Virtual-hosted-style requests aren't supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must also follow the format `bucket-base-name--zone-id--x-s3` (for example, `DOC-EXAMPLE-BUCKET--usw2-az1--x-s3`). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the Amazon S3 User Guide |
| `ContentMD5` | string | header `Content-MD5` | no |  | The Base64 encoded 128-bit `MD5` digest of the server-side encryption configuration.<br>For requests made using the Amazon Web Services Command Line Interface (CLI) or Amazon Web Services SDKs, this field is calculated automatically.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | header `x-amz-sdk-checksum-algorithm` | no |  | Indicates the algorithm used to create the checksum for the request when you use the SDK. This header will not provide any additional functionality if you don't use the SDK. When you send this header, there must be a corresponding `x-amz-checksum` or `x-amz-trailer` header sent. Otherwise, Amazon S3 fails the request with the HTTP status code `400 Bad Request`. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide.<br>If you provide an individual checksum, Amazon S3 ignores any provided `ChecksumAlgorithm` parameter.<br>Note:<br>For directory buckets, when you use Amazon Web Services SDKs, `CRC32` is the default checksum algorithm that's used for performance. |
| `ServerSideEncryptionConfiguration` | [ServerSideEncryptionConfiguration](shapes-2.md#serversideencryptionconfiguration) | payload | yes |  |  |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied).<br>Note:<br>For directory buckets, this header is not supported in this API operation. If you specify this header, the request fails with the HTTP status code `501 Not Implemented`. |

Response: none

### `PutBucketIntelligentTieringConfiguration`

- Note:<br>This operation is not supported for directory buckets.<br>Puts a S3 Intelligent-Tiering configuration to the specified bucket. You can have up to 1,000 S3 Intelligent-Tiering configurations per bucket.<br>The S3 Intelligent-Tiering storage class is designed to optimize storage costs by automatically moving data to the most cost-effective storage access tier, without performance impact or operational overhead. S3 Intelligent-Tiering delivers automatic cost savings in three low latency and high throughput access tiers. To get the lowest storage cost on data that can be accessed in minutes to hours, you can choose to activate additional archiving capabilities.<br>The S3 Intelligent-Tiering storage class is the ideal storage class for data with unknown, changing, or unpredictable access patterns, independent of object size or retention period. If the size of an object is less than 128 KB, it is not monitored and not eligible for auto-tiering. Smaller objects can be stored, but they are always charged at the Frequent Access tier rates in the S3 Intelligent-Tiering storage class.<br>For more information, see [Storage class for automatically optimizing frequently and infrequently accessed objects](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage-class-intro.html#sc-dynamic-data-access).<br>Operations related to `PutBucketIntelligentTieringConfiguration` include:<br>- [DeleteBucketIntelligentTieringConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketIntelligentTieringConfiguration.html)<br>- [GetBucketIntelligentTieringConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketIntelligentTieringConfiguration.html)<br>- [ListBucketIntelligentTieringConfigurations](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListBucketIntelligentTieringConfigurations.html)<br>Note:<br>You only need S3 Intelligent-Tiering enabled on a bucket if you want to automatically move objects stored in the S3 Intelligent-Tiering storage class to the Archive Access or Deep Archive Access tier.<br>`PutBucketIntelligentTieringConfiguration` has the following special errors:<br>HTTP 400 Bad Request Error<br>Code: InvalidArgument<br>Cause: Invalid Argument<br>HTTP 400 Bad Request Error<br>Code: TooManyConfigurations<br>Cause: You are attempting to create a new configuration but have already reached the 1,000-configuration limit.<br>HTTP 403 Forbidden Error<br>Cause: You are not the owner of the specified bucket, or you do not have the `s3:PutIntelligentTieringConfiguration` bucket permission to set the configuration on the bucket.<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `PUT /{Bucket}?intelligent-tiering` (success 200)
- CLI: `aws s3api put-bucket-intelligent-tiering-configuration`
- boto3: `put_bucket_intelligent_tiering_configuration` (client `s3`)
- IAM actions: `s3:PutIntelligentTieringConfiguration`

Request (`PutBucketIntelligentTieringConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the Amazon S3 bucket whose configuration you want to modify or retrieve. |
| `Id` | string | query `id` | yes |  | The ID used to identify the S3 Intelligent-Tiering configuration. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |
| `IntelligentTieringConfiguration` | [IntelligentTieringConfiguration](shapes-1.md#intelligenttieringconfiguration) | payload | yes |  | Container for S3 Intelligent-Tiering configuration. |

Response: none

### `PutBucketInventoryConfiguration`

- This implementation of the `PUT` action adds an S3 Inventory configuration (identified by the inventory ID) to the bucket. You can have up to 1,000 inventory configurations per bucket.<br>Amazon S3 inventory generates inventories of the objects in the bucket on a daily or weekly basis, and the results are published to a flat file. The bucket that is inventoried is called the source bucket, and the bucket where the inventory flat file is stored is called the destination bucket. The destination bucket must be in the same Amazon Web Services Region as the source bucket.<br>When you configure an inventory for a source bucket, you specify the destination bucket where you want the inventory to be stored, and whether to generate the inventory daily or weekly. You can also configure what object metadata to include and whether to inventory all object versions or only current versions. For more information, see [Amazon S3 Inventory](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage-inventory.html) in the Amazon S3 User Guide.<br>Important:<br>You must create a bucket policy on the destination bucket to grant permissions to Amazon S3 to write objects to the bucket in the defined location. For an example policy, see [Granting Permissions for Amazon S3 Inventory and Storage Class Analysis](https://docs.aws.amazon.com/AmazonS3/latest/dev/example-bucket-policies.html#example-bucket-policies-use-case-9).<br>Note:<br>Directory buckets - For directory buckets, you must make requests for this API operation to the Regional endpoint. These endpoints support path-style requests in the format `https://s3express-control.region-code.amazonaws.com/bucket-name`. Virtual-hosted-style requests aren't supported. For more information about endpoints in Availability Zones, see [Regional and Zonal endpoints for directory buckets in Availability Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/endpoint-directory-buckets-AZ.html) in the Amazon S3 User Guide. For more information about endpoints in Local Zones, see [Concepts for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html) in the Amazon S3 User Guide.<br>Permissions<br>To use this operation, you must have permission to perform the `s3:PutInventoryConfiguration` action. The bucket owner has this permission by default and can grant this permission to others.<br>The `s3:PutInventoryConfiguration` permission allows a user to create an [S3 Inventory](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory.html) report that includes all object metadata fields available and to specify the destination bucket to store the inventory. A user with read access to objects in the destination bucket can also access all object metadata fields that are available in the inventory report.<br>- General purpose bucket permissions - The `s3:PutInventoryConfiguration` permission is required in a policy. For more information about general purpose buckets permissions, see [Using Bucket Policies and User Policies](https://docs.aws.amazon.com/AmazonS3/latest/dev/using-iam-policies.html) in the Amazon S3 User Guide.<br>- Directory bucket permissions - To grant access to this API operation, you must have the `s3express:PutInventoryConfiguration` permission in an IAM identity-based policy instead of a bucket policy. For more information about directory bucket policies and permissions, see [Amazon Web Services Identity and Access Management (IAM) for S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html) in the Amazon S3 User Guide.<br>To restrict access to an inventory report, see [Restricting access to an Amazon S3 Inventory report](https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies.html#example-bucket-policies-s3-inventory) in the Amazon S3 User Guide. For more information about the metadata fields available in S3 Inventory, see [Amazon S3 Inventory lists](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-inventory.html#storage-inventory-contents) in the Amazon S3 User Guide. For more information about permissions, see [Permissions related to bucket subresource operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-with-s3-actions.html#using-with-s3-actions-related-to-bucket-subresources) and [Identity and access management in Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-access-control.html) in the Amazon S3 User Guide.<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `s3express-control.region-code.amazonaws.com`.<br>`PutBucketInventoryConfiguration` has the following special errors:<br>HTTP 400 Bad Request Error<br>Code: InvalidArgument<br>Cause: Invalid Argument<br>HTTP 400 Bad Request Error<br>Code: TooManyConfigurations<br>Cause: You are attempting to create a new configuration but have already reached the 1,000-configuration limit.<br>HTTP 403 Forbidden Error<br>Cause: You are not the owner of the specified bucket, or you do not have the `s3:PutInventoryConfiguration` bucket permission to set the configuration on the bucket.<br>The following operations are related to `PutBucketInventoryConfiguration`:<br>- [GetBucketInventoryConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketInventoryConfiguration.html)<br>- [DeleteBucketInventoryConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketInventoryConfiguration.html)<br>- [ListBucketInventoryConfigurations](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListBucketInventoryConfigurations.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `PUT /{Bucket}?inventory` (success 200)
- CLI: `aws s3api put-bucket-inventory-configuration`
- boto3: `put_bucket_inventory_configuration` (client `s3`)
- IAM actions: `s3:PutInventoryConfiguration`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3express:PutInventoryConfiguration`

Request (`PutBucketInventoryConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket where the inventory configuration will be stored.<br>Directory buckets - When you use this operation with a directory bucket, you must use path-style requests in the format `https://s3express-control.region-code.amazonaws.com/bucket-name`. Virtual-hosted-style requests aren't supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must also follow the format `bucket-base-name--zone-id--x-s3` (for example, `DOC-EXAMPLE-BUCKET--usw2-az1--x-s3`). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the Amazon S3 User Guide |
| `Id` | string | query `id` | yes |  | The ID used to identify the inventory configuration. |
| `InventoryConfiguration` | [InventoryConfiguration](shapes-1.md#inventoryconfiguration) | payload | yes |  | Specifies the inventory configuration. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied).<br>Note:<br>For directory buckets, this header is not supported in this API operation. If you specify this header, the request fails with the HTTP status code `501 Not Implemented`. |

Response: none

### `PutBucketLifecycleConfiguration`

- Creates a new lifecycle configuration for the bucket or replaces an existing lifecycle configuration. Keep in mind that this will overwrite an existing lifecycle configuration, so if you want to retain any configuration details, they must be included in the new lifecycle configuration. For information about lifecycle configuration, see [Managing your storage lifecycle](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html).<br>Note:<br>Bucket lifecycle configuration now supports specifying a lifecycle rule using an object key name prefix, one or more object tags, object size, or any combination of these. Accordingly, this section describes the latest API. The previous version of the API supported filtering based only on an object key name prefix, which is supported for backward compatibility. For the related API description, see [PutBucketLifecycle](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketLifecycle.html).<br>Rules<br>You specify the lifecycle configuration in your request body. The lifecycle configuration is specified as XML consisting of one or more rules. An Amazon S3 Lifecycle configuration can have up to 1,000 rules. This limit is not adjustable.<br>Bucket lifecycle configuration supports specifying a lifecycle rule using an object key name prefix, one or more object tags, object size, or any combination of these. Accordingly, this section describes the latest API. The previous version of the API supported filtering based only on an object key name prefix, which is supported for backward compatibility for general purpose buckets. For the related API description, see [PutBucketLifecycle](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketLifecycle.html).<br>Note:<br>Lifecyle configurations for directory buckets only support expiring objects and cancelling multipart uploads. Expiring of versioned objects,transitions and tag filters are not supported.<br>A lifecycle rule consists of the following:<br>- A filter identifying a subset of objects to which the rule applies. The filter can be based on a key name prefix, object tags, object size, or any combination of these.<br>- A status indicating whether the rule is in effect.<br>- One or more lifecycle transition and expiration actions that you want Amazon S3 to perform on the objects identified by the filter. If the state of your bucket is versioning-enabled or versioning-suspended, you can have many versions of the same object (one current version and zero or more noncurrent versions). Amazon S3 provides predefined actions that you can specify for current and noncurrent object versions.<br>For more information, see [Object Lifecycle Management](https://docs.aws.amazon.com/AmazonS3/latest/dev/object-lifecycle-mgmt.html) and [Lifecycle Configuration Elements](https://docs.aws.amazon.com/AmazonS3/latest/dev/intro-lifecycle-rules.html).<br>Permissions<br>- General purpose bucket permissions - By default, all Amazon S3 resources are private, including buckets, objects, and related subresources (for example, lifecycle configuration and website configuration). Only the resource owner (that is, the Amazon Web Services account that created it) can access the resource. The resource owner can optionally grant access permissions to others by writing an access policy. For this operation, a user must have the `s3:PutLifecycleConfiguration` permission.<br>You can also explicitly deny permissions. An explicit deny also supersedes any other permissions. If you want to block users or accounts from removing or deleting objects from your bucket, you must deny them permissions for the following actions:<br>- `s3:DeleteObject`<br>- `s3:DeleteObjectVersion`<br>- `s3:PutLifecycleConfiguration`<br>For more information about permissions, see [Managing Access Permissions to Your Amazon S3 Resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-access-control.html).<br>- Directory bucket permissions - You must have the `s3express:PutLifecycleConfiguration` permission in an IAM identity-based policy to use this operation. Cross-account access to this API operation isn't supported. The resource owner can optionally grant access permissions to others by creating a role or user for them as long as they are within the same account as the owner and resource.<br>For more information about directory bucket policies and permissions, see [Authorizing Regional endpoint APIs with IAM](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html) in the Amazon S3 User Guide.<br>Note:<br>Directory buckets - For directory buckets, you must make requests for this API operation to the Regional endpoint. These endpoints support path-style requests in the format `https://s3express-control.region-code.amazonaws.com/bucket-name`. Virtual-hosted-style requests aren't supported. For more information about endpoints in Availability Zones, see [Regional and Zonal endpoints for directory buckets in Availability Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/endpoint-directory-buckets-AZ.html) in the Amazon S3 User Guide. For more information about endpoints in Local Zones, see [Concepts for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html) in the Amazon S3 User Guide.<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `s3express-control.region.amazonaws.com`.<br>The following operations are related to `PutBucketLifecycleConfiguration`:<br>- [GetBucketLifecycleConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketLifecycleConfiguration.html)<br>- [DeleteBucketLifecycle](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketLifecycle.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `PUT /{Bucket}?lifecycle` (success 200)
- CLI: `aws s3api put-bucket-lifecycle-configuration`
- boto3: `put_bucket_lifecycle_configuration` (client `s3`)
- IAM actions: `s3:PutLifecycleConfiguration`, `s3express:PutLifecycleConfiguration`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3:DeleteObject`, `s3:DeleteObjectVersion`

Request (`PutBucketLifecycleConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket for which to set the configuration. |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | header `x-amz-sdk-checksum-algorithm` | no |  | Indicates the algorithm used to create the checksum for the request when you use the SDK. This header will not provide any additional functionality if you don't use the SDK. When you send this header, there must be a corresponding `x-amz-checksum` or `x-amz-trailer` header sent. Otherwise, Amazon S3 fails the request with the HTTP status code `400 Bad Request`. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide.<br>If you provide an individual checksum, Amazon S3 ignores any provided `ChecksumAlgorithm` parameter. |
| `LifecycleConfiguration` | [BucketLifecycleConfiguration](shapes-1.md#bucketlifecycleconfiguration) | payload | no |  | Container for lifecycle rules. You can add as many as 1,000 rules. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied).<br>Note:<br>This parameter applies to general purpose buckets only. It is not supported for directory bucket lifecycle configurations. |
| `TransitionDefaultMinimumObjectSize` | [TransitionDefaultMinimumObjectSize](shapes-2.md#transitiondefaultminimumobjectsize) | header `x-amz-transition-default-minimum-object-size` | no |  | Indicates which default minimum object size behavior is applied to the lifecycle configuration.<br>Note:<br>This parameter applies to general purpose buckets only. It is not supported for directory bucket lifecycle configurations.<br>- `all_storage_classes_128K` - Objects smaller than 128 KB will not transition to any storage class by default.<br>- `varies_by_storage_class` - Objects smaller than 128 KB will transition to Glacier Flexible Retrieval or Glacier Deep Archive storage classes. By default, all other storage classes will prevent transitions smaller than 128 KB.<br>To customize the minimum object size for any transition you can add a filter that specifies a custom `ObjectSizeGreaterThan` or `ObjectSizeLessThan` in the body of your transition rule. Custom filters always take precedence over the default transition behavior. |

Response (`PutBucketLifecycleConfigurationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TransitionDefaultMinimumObjectSize` | [TransitionDefaultMinimumObjectSize](shapes-2.md#transitiondefaultminimumobjectsize) | header `x-amz-transition-default-minimum-object-size` |  | Indicates which default minimum object size behavior is applied to the lifecycle configuration.<br>Note:<br>This parameter applies to general purpose buckets only. It is not supported for directory bucket lifecycle configurations.<br>- `all_storage_classes_128K` - Objects smaller than 128 KB will not transition to any storage class by default.<br>- `varies_by_storage_class` - Objects smaller than 128 KB will transition to Glacier Flexible Retrieval or Glacier Deep Archive storage classes. By default, all other storage classes will prevent transitions smaller than 128 KB.<br>To customize the minimum object size for any transition you can add a filter that specifies a custom `ObjectSizeGreaterThan` or `ObjectSizeLessThan` in the body of your transition rule. Custom filters always take precedence over the default transition behavior. |

Example from the model (`smithy.api#examples` of `PutBucketLifecycleConfiguration`, lines 43141-43167 of the model file, verbatim): Put bucket lifecycle

```json
          {
            "title": "Put bucket lifecycle",
            "documentation": "The following example replaces existing lifecycle configuration, if any, on the specified bucket. ",
            "input": {
              "Bucket": "examplebucket",
              "LifecycleConfiguration": {
                "Rules": [
                  {
                    "Filter": {
                      "Prefix": "documents/"
                    },
                    "Status": "Enabled",
                    "Transitions": [
                      {
                        "Days": 365,
                        "StorageClass": "GLACIER"
                      }
                    ],
                    "Expiration": {
                      "Days": 3650
                    },
                    "ID": "TestOnly"
                  }
                ]
              }
            }
          }
```

### `PutBucketLogging`

- Important:<br>End of support notice: As of October 1, 2025, Amazon S3 has discontinued support for Email Grantee Access Control Lists (ACLs). If you attempt to use an Email Grantee ACL in a request after October 1, 2025, the request will receive an `HTTP 405` (Method Not Allowed) error.<br>This change affects the following Amazon Web Services Regions: US East (N. Virginia), US West (N. California), US West (Oregon), Asia Pacific (Singapore), Asia Pacific (Sydney), Asia Pacific (Tokyo), Europe (Ireland), and South America (São Paulo).<br>Note:<br>This operation is not supported for directory buckets.<br>Set the logging parameters for a bucket and to specify permissions for who can view and modify the logging parameters. All logs are saved to buckets in the same Amazon Web Services Region as the source bucket. To set the logging status of a bucket, you must be the bucket owner.<br>The bucket owner is automatically granted FULL_CONTROL to all logs. You use the `Grantee` request element to grant access to other people. The `Permissions` request element specifies the kind of access the grantee has to the logs.<br>Important:<br>If the target bucket for log delivery uses the bucket owner enforced setting for S3 Object Ownership, you can't use the `Grantee` request element to grant access to others. Permissions can only be granted using policies. For more information, see [Permissions for server access log delivery](https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html#grant-log-delivery-permissions-general) in the Amazon S3 User Guide.<br>Grantee Values<br>You can specify the person (grantee) to whom you're assigning access rights (by using request elements) in the following ways. For examples of how to specify these grantee values in JSON format, see the Amazon Web Services CLI example in [Enabling Amazon S3 server access logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html) in the Amazon S3 User Guide.<br>- By the person's ID:<br>`<Grantee xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:type="CanonicalUser"><ID><>ID<></ID><DisplayName><>GranteesEmail<></DisplayName> </Grantee>`<br>`DisplayName` is optional and ignored in the request.<br>- By Email address:<br>`<Grantee xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:type="AmazonCustomerByEmail"><EmailAddress><>Grantees@email.com<></EmailAddress></Grantee>`<br>The grantee is resolved to the `CanonicalUser` and, in a response to a `GETObjectAcl` request, appears as the CanonicalUser.<br>- By URI:<br>`<Grantee xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:type="Group"><URI><>http://acs.amazonaws.com/groups/global/AuthenticatedUsers<></URI></Grantee>`<br>To enable logging, you use `LoggingEnabled` and its children request elements. To disable logging, you use an empty `BucketLoggingStatus` request element:<br>`<BucketLoggingStatus xmlns="http://doc.s3.amazonaws.com/2006-03-01" />`<br>For more information about server access logging, see [Server Access Logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html) in the Amazon S3 User Guide.<br>For more information about creating a bucket, see [CreateBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html). For more information about returning the logging status of a bucket, see [GetBucketLogging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketLogging.html).<br>The following operations are related to `PutBucketLogging`:<br>- [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html)<br>- [DeleteBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucket.html)<br>- [CreateBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html)<br>- [GetBucketLogging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketLogging.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `PUT /{Bucket}?logging` (success 200)
- CLI: `aws s3api put-bucket-logging`
- boto3: `put_bucket_logging` (client `s3`)
- IAM actions: `s3:PutBucketLogging`

Request (`PutBucketLoggingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket for which to set the logging parameters. |
| `BucketLoggingStatus` | [BucketLoggingStatus](shapes-1.md#bucketloggingstatus) | payload | yes |  | Container for logging status information. |
| `ContentMD5` | string | header `Content-MD5` | no |  | The MD5 hash of the `PutBucketLogging` request body.<br>For requests made using the Amazon Web Services Command Line Interface (CLI) or Amazon Web Services SDKs, this field is calculated automatically. |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | header `x-amz-sdk-checksum-algorithm` | no |  | Indicates the algorithm used to create the checksum for the request when you use the SDK. This header will not provide any additional functionality if you don't use the SDK. When you send this header, there must be a corresponding `x-amz-checksum` or `x-amz-trailer` header sent. Otherwise, Amazon S3 fails the request with the HTTP status code `400 Bad Request`. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide.<br>If you provide an individual checksum, Amazon S3 ignores any provided `ChecksumAlgorithm` parameter. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response: none

Example from the model (`smithy.api#examples` of `PutBucketLogging`, lines 43259-43280 of the model file, verbatim): Set logging configuration for a bucket

```json
          {
            "title": "Set logging configuration for a bucket",
            "documentation": "The following example sets logging policy on a bucket. For the Log Delivery group to deliver logs to the destination bucket, it needs permission for the READ_ACP action which the policy grants.",
            "input": {
              "Bucket": "sourcebucket",
              "BucketLoggingStatus": {
                "LoggingEnabled": {
                  "TargetBucket": "targetbucket",
                  "TargetPrefix": "MyBucketLogs/",
                  "TargetGrants": [
                    {
                      "Grantee": {
                        "Type": "Group",
                        "URI": "http://acs.amazonaws.com/groups/global/AllUsers"
                      },
                      "Permission": "READ"
                    }
                  ]
                }
              }
            }
          }
```

### `PutBucketMetricsConfiguration`

- Sets a metrics configuration (specified by the metrics configuration ID) for the bucket. You can have up to 1,000 metrics configurations per bucket. If you're updating an existing metrics configuration, note that this is a full replacement of the existing metrics configuration. If you don't include the elements you want to keep, they are erased.<br>Note:<br>Directory buckets - For directory buckets, you must make requests for this API operation to the Regional endpoint. These endpoints support path-style requests in the format `https://s3express-control.region-code.amazonaws.com/bucket-name`. Virtual-hosted-style requests aren't supported. For more information about endpoints in Availability Zones, see [Regional and Zonal endpoints for directory buckets in Availability Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/endpoint-directory-buckets-AZ.html) in the Amazon S3 User Guide. For more information about endpoints in Local Zones, see [Concepts for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html) in the Amazon S3 User Guide.<br>Permissions<br>To use this operation, you must have permissions to perform the `s3:PutMetricsConfiguration` action. The bucket owner has this permission by default. The bucket owner can grant this permission to others. For more information about permissions, see [Permissions Related to Bucket Subresource Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-with-s3-actions.html#using-with-s3-actions-related-to-bucket-subresources) and [Managing Access Permissions to Your Amazon S3 Resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-access-control.html).<br>- General purpose bucket permissions - The `s3:PutMetricsConfiguration` permission is required in a policy. For more information about general purpose buckets permissions, see [Using Bucket Policies and User Policies](https://docs.aws.amazon.com/AmazonS3/latest/dev/using-iam-policies.html) in the Amazon S3 User Guide.<br>- Directory bucket permissions - To grant access to this API operation, you must have the `s3express:PutMetricsConfiguration` permission in an IAM identity-based policy instead of a bucket policy. Cross-account access to this API operation isn't supported. This operation can only be performed by the Amazon Web Services account that owns the resource. For more information about directory bucket policies and permissions, see [Amazon Web Services Identity and Access Management (IAM) for S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html) in the Amazon S3 User Guide.<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `s3express-control.region-code.amazonaws.com`.<br>For information about CloudWatch request metrics for Amazon S3, see [Monitoring Metrics with Amazon CloudWatch](https://docs.aws.amazon.com/AmazonS3/latest/dev/cloudwatch-monitoring.html).<br>The following operations are related to `PutBucketMetricsConfiguration`:<br>- [DeleteBucketMetricsConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketMetricsConfiguration.html)<br>- [GetBucketMetricsConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketMetricsConfiguration.html)<br>- [ListBucketMetricsConfigurations](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListBucketMetricsConfigurations.html)<br>`PutBucketMetricsConfiguration` has the following special error:<br>- Error code: `TooManyConfigurations`<br>- Description: You are attempting to create a new configuration but have already reached the 1,000-configuration limit.<br>- HTTP Status Code: HTTP 400 Bad Request<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `PUT /{Bucket}?metrics` (success 200)
- CLI: `aws s3api put-bucket-metrics-configuration`
- boto3: `put_bucket_metrics_configuration` (client `s3`)
- IAM actions: `s3:PutMetricsConfiguration`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3express:PutMetricsConfiguration`

Request (`PutBucketMetricsConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket for which the metrics configuration is set.<br>Directory buckets - When you use this operation with a directory bucket, you must use path-style requests in the format `https://s3express-control.region-code.amazonaws.com/bucket-name`. Virtual-hosted-style requests aren't supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must also follow the format `bucket-base-name--zone-id--x-s3` (for example, `DOC-EXAMPLE-BUCKET--usw2-az1--x-s3`). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the Amazon S3 User Guide |
| `Id` | string | query `id` | yes |  | The ID used to identify the metrics configuration. The ID has a 64 character limit and can only contain letters, numbers, periods, dashes, and underscores. |
| `MetricsConfiguration` | [MetricsConfiguration](shapes-2.md#metricsconfiguration) | payload | yes |  | Specifies the metrics configuration. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied).<br>Note:<br>For directory buckets, this header is not supported in this API operation. If you specify this header, the request fails with the HTTP status code `501 Not Implemented`. |

Response: none

### `PutBucketNotificationConfiguration`

- Note:<br>This operation is not supported for directory buckets.<br>Enables notifications of specified events for a bucket. For more information about event notifications, see [Configuring Event Notifications](https://docs.aws.amazon.com/AmazonS3/latest/dev/NotificationHowTo.html).<br>Using this API, you can replace an existing notification configuration. The configuration is an XML file that defines the event types that you want Amazon S3 to publish and the destination where you want Amazon S3 to publish an event notification when it detects an event of the specified type.<br>By default, your bucket has no event notifications configured. That is, the notification configuration will be an empty `NotificationConfiguration`.<br>`<NotificationConfiguration>`<br>`</NotificationConfiguration>`<br>This action replaces the existing notification configuration with the configuration you include in the request body.<br>After Amazon S3 receives this request, it first verifies that any Amazon Simple Notification Service (Amazon SNS) or Amazon Simple Queue Service (Amazon SQS) destination exists, and that the bucket owner has permission to publish to it by sending a test notification. In the case of Lambda destinations, Amazon S3 verifies that the Lambda function permissions grant Amazon S3 permission to invoke the function from the Amazon S3 bucket. For more information, see [Configuring Notifications for Amazon S3 Events](https://docs.aws.amazon.com/AmazonS3/latest/dev/NotificationHowTo.html).<br>You can disable notifications by adding the empty NotificationConfiguration element.<br>For more information about the number of event notification configurations that you can create per bucket, see [Amazon S3 service quotas](https://docs.aws.amazon.com/general/latest/gr/s3.html#limits_s3) in Amazon Web Services General Reference.<br>By default, only the bucket owner can configure notifications on a bucket. However, bucket owners can use a bucket policy to grant permission to other users to set this configuration with the required `s3:PutBucketNotification` permission.<br>Note:<br>The PUT notification is an atomic operation. For example, suppose your notification configuration includes SNS topic, SQS queue, and Lambda function configurations. When you send a PUT request with this configuration, Amazon S3 sends test messages to your SNS topic. If the message fails, the entire PUT action will fail, and Amazon S3 will not add the configuration to your bucket.<br>If the configuration in the request body includes only one `TopicConfiguration` specifying only the `s3:ReducedRedundancyLostObject` event type, the response will also include the `x-amz-sns-test-message-id` header containing the message ID of the test notification sent to the topic.<br>The following action is related to `PutBucketNotificationConfiguration`:<br>- [GetBucketNotificationConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketNotificationConfiguration.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `PUT /{Bucket}?notification` (success 200)
- CLI: `aws s3api put-bucket-notification-configuration`
- boto3: `put_bucket_notification_configuration` (client `s3`)
- IAM actions: `s3:PutBucketNotification`

Request (`PutBucketNotificationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket. |
| `NotificationConfiguration` | [NotificationConfiguration](shapes-2.md#notificationconfiguration) | payload | yes |  |  |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |
| `SkipDestinationValidation` | boolean | header `x-amz-skip-destination-validation` | no |  | Skips validation of Amazon SQS, Amazon SNS, and Lambda destinations. True or false value. |

Response: none

Example from the model (`smithy.api#examples` of `PutBucketNotificationConfiguration`, lines 43419-43435 of the model file, verbatim): Set notification configuration for a bucket

```json
          {
            "title": "Set notification configuration for a bucket",
            "documentation": "The following example sets notification configuration on a bucket to publish the object created events to an SNS topic.",
            "input": {
              "Bucket": "examplebucket",
              "NotificationConfiguration": {
                "TopicConfigurations": [
                  {
                    "TopicArn": "arn:aws:sns:us-west-2:123456789012:s3-notification-topic",
                    "Events": [
                      "s3:ObjectCreated:*"
                    ]
                  }
                ]
              }
            }
          }
```

### `PutBucketOwnershipControls`

- Note:<br>This operation is not supported for directory buckets.<br>Creates or modifies `OwnershipControls` for an Amazon S3 bucket. To use this operation, you must have the `s3:PutBucketOwnershipControls` permission. For more information about Amazon S3 permissions, see [Specifying permissions in a policy](https://docs.aws.amazon.com/AmazonS3/latest/user-guide/using-with-s3-actions.html).<br>For information about Amazon S3 Object Ownership, see [Using object ownership](https://docs.aws.amazon.com/AmazonS3/latest/user-guide/about-object-ownership.html).<br>The following operations are related to `PutBucketOwnershipControls`:<br>- GetBucketOwnershipControls<br>- DeleteBucketOwnershipControls<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `PUT /{Bucket}?ownershipControls` (success 200)
- CLI: `aws s3api put-bucket-ownership-controls`
- boto3: `put_bucket_ownership_controls` (client `s3`)
- IAM actions: `s3:PutBucketOwnershipControls`

Request (`PutBucketOwnershipControlsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the Amazon S3 bucket whose `OwnershipControls` you want to set. |
| `ContentMD5` | string | header `Content-MD5` | no |  | The MD5 hash of the `OwnershipControls` request body.<br>For requests made using the Amazon Web Services Command Line Interface (CLI) or Amazon Web Services SDKs, this field is calculated automatically. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |
| `OwnershipControls` | [OwnershipControls](shapes-2.md#ownershipcontrols) | payload | yes |  | The `OwnershipControls` (BucketOwnerEnforced, BucketOwnerPreferred, or ObjectWriter) that you want to apply to this Amazon S3 bucket. |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | header `x-amz-sdk-checksum-algorithm` | no |  | Indicates the algorithm used to create the checksum for the object when you use the SDK. This header will not provide any additional functionality if you don't use the SDK. When you send this header, there must be a corresponding `x-amz-checksum-algorithm` header sent. Otherwise, Amazon S3 fails the request with the HTTP status code `400 Bad Request`. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide.<br>If you provide an individual checksum, Amazon S3 ignores any provided `ChecksumAlgorithm` parameter. |

Response: none

### `PutBucketPolicy`

- Applies an Amazon S3 bucket policy to an Amazon S3 bucket.<br>Note:<br>Directory buckets - For directory buckets, you must make requests for this API operation to the Regional endpoint. These endpoints support path-style requests in the format `https://s3express-control.region-code.amazonaws.com/bucket-name`. Virtual-hosted-style requests aren't supported. For more information about endpoints in Availability Zones, see [Regional and Zonal endpoints for directory buckets in Availability Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/endpoint-directory-buckets-AZ.html) in the Amazon S3 User Guide. For more information about endpoints in Local Zones, see [Concepts for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html) in the Amazon S3 User Guide.<br>Permissions<br>If you are using an identity other than the root user of the Amazon Web Services account that owns the bucket, the calling identity must both have the `PutBucketPolicy` permissions on the specified bucket and belong to the bucket owner's account in order to use this operation.<br>If you don't have `PutBucketPolicy` permissions, Amazon S3 returns a `403 Access Denied` error. If you have the correct permissions, but you're not using an identity that belongs to the bucket owner's account, Amazon S3 returns a `405 Method Not Allowed` error.<br>Important:<br>To ensure that bucket owners don't inadvertently lock themselves out of their own buckets, the root principal in a bucket owner's Amazon Web Services account can perform the `GetBucketPolicy`, `PutBucketPolicy`, and `DeleteBucketPolicy` API actions, even if their bucket policy explicitly denies the root principal's access. Bucket owner root principals can only be blocked from performing these API actions by VPC endpoint policies and Amazon Web Services Organizations policies.<br>- General purpose bucket permissions - The `s3:PutBucketPolicy` permission is required in a policy. For more information about general purpose buckets bucket policies, see [Using Bucket Policies and User Policies](https://docs.aws.amazon.com/AmazonS3/latest/dev/using-iam-policies.html) in the Amazon S3 User Guide.<br>- Directory bucket permissions - To grant access to this API operation, you must have the `s3express:PutBucketPolicy` permission in an IAM identity-based policy instead of a bucket policy. Cross-account access to this API operation isn't supported. This operation can only be performed by the Amazon Web Services account that owns the resource. For more information about directory bucket policies and permissions, see [Amazon Web Services Identity and Access Management (IAM) for S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam.html) in the Amazon S3 User Guide.<br>Example bucket policies<br>General purpose buckets example bucket policies - See [Bucket policy examples](https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies.html) in the Amazon S3 User Guide.<br>Directory bucket example bucket policies - See [Example bucket policies for S3 Express One Zone](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-security-iam-example-bucket-policies.html) in the Amazon S3 User Guide.<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `s3express-control.region-code.amazonaws.com`.<br>The following operations are related to `PutBucketPolicy`:<br>- [CreateBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html)<br>- [DeleteBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucket.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `PUT /{Bucket}?policy` (success 200)
- CLI: `aws s3api put-bucket-policy`
- boto3: `put_bucket_policy` (client `s3`)
- IAM actions: `s3:PutBucketPolicy`, `s3express:PutBucketPolicy`

Request (`PutBucketPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket.<br>Directory buckets - When you use this operation with a directory bucket, you must use path-style requests in the format `https://s3express-control.region-code.amazonaws.com/bucket-name`. Virtual-hosted-style requests aren't supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must also follow the format `bucket-base-name--zone-id--x-s3` (for example, `DOC-EXAMPLE-BUCKET--usw2-az1--x-s3`). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the Amazon S3 User Guide |
| `ContentMD5` | string | header `Content-MD5` | no |  | The MD5 hash of the request body.<br>For requests made using the Amazon Web Services Command Line Interface (CLI) or Amazon Web Services SDKs, this field is calculated automatically.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | header `x-amz-sdk-checksum-algorithm` | no |  | Indicates the algorithm used to create the checksum for the request when you use the SDK. This header will not provide any additional functionality if you don't use the SDK. When you send this header, there must be a corresponding `x-amz-checksum-algorithm` or `x-amz-trailer` header sent. Otherwise, Amazon S3 fails the request with the HTTP status code `400 Bad Request`.<br>For the `x-amz-checksum-algorithm` header, replace `algorithm` with the supported algorithm from the following list:<br>- `CRC32`<br>- `CRC32C`<br>- `CRC64NVME`<br>- `MD5`<br>- `SHA1`<br>- `SHA256`<br>- `SHA512`<br>- `XXHASH3`<br>- `XXHASH64`<br>- `XXHASH128`<br>For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide.<br>If the individual checksum value you provide through `x-amz-checksum-algorithm` doesn't match the checksum algorithm you set through `x-amz-sdk-checksum-algorithm`, Amazon S3 fails the request with a `BadDigest` error.<br>Note:<br>For directory buckets, when you use Amazon Web Services SDKs, `CRC32` is the default checksum algorithm that's used for performance. |
| `ConfirmRemoveSelfBucketAccess` | boolean | header `x-amz-confirm-remove-self-bucket-access` | no |  | Set this parameter to true to confirm that you want to remove your permissions to change this bucket policy in the future.<br>Note:<br>This functionality is not supported for directory buckets. |
| `Policy` | string | payload | yes |  | The bucket policy as a JSON document.<br>For directory buckets, the only IAM action supported in the bucket policy is `s3express:CreateSession`. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied).<br>Note:<br>For directory buckets, this header is not supported in this API operation. If you specify this header, the request fails with the HTTP status code `501 Not Implemented`. |

Response: none

Example from the model (`smithy.api#examples` of `PutBucketPolicy`, lines 43580-43587 of the model file, verbatim): Set bucket policy

```json
          {
            "title": "Set bucket policy",
            "documentation": "The following example sets a permission policy on a bucket.",
            "input": {
              "Bucket": "examplebucket",
              "Policy": "{\"Version\": \"2012-10-17\", \"Statement\": [{ \"Sid\": \"id-1\",\"Effect\": \"Allow\",\"Principal\": {\"AWS\": \"arn:aws:iam::123456789012:root\"}, \"Action\": [ \"s3:PutObject\",\"s3:PutObjectAcl\"], \"Resource\": [\"arn:aws:s3:::acl3/*\" ] } ]}"
            }
          }
```

### `PutBucketReplication`

- Note:<br>This operation is not supported for directory buckets.<br>Creates a replication configuration or replaces an existing one. For more information, see [Replication](https://docs.aws.amazon.com/AmazonS3/latest/dev/replication.html) in the Amazon S3 User Guide.<br>Specify the replication configuration in the request body. In the replication configuration, you provide the name of the destination bucket or buckets where you want Amazon S3 to replicate objects, the IAM role that Amazon S3 can assume to replicate objects on your behalf, and other relevant information. You can invoke this request for a specific Amazon Web Services Region by using the [`aws:RequestedRegion`](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-requestedregion) condition key.<br>A replication configuration must include at least one rule, and can contain a maximum of 1,000. Each rule identifies a subset of objects to replicate by filtering the objects in the source bucket. To choose additional subsets of objects to replicate, add a rule for each subset.<br>To specify a subset of the objects in the source bucket to apply a replication rule to, add the Filter element as a child of the Rule element. You can filter objects based on an object key prefix, one or more object tags, or both. When you add the Filter element in the configuration, you must also add the following elements: `DeleteMarkerReplication`, `Status`, and `Priority`.<br>Note:<br>If you are using an earlier version of the replication configuration, Amazon S3 handles replication of delete markers differently. For more information, see [Backward Compatibility](https://docs.aws.amazon.com/AmazonS3/latest/dev/replication-add-config.html#replication-backward-compat-considerations).<br>For information about enabling versioning on a bucket, see [Using Versioning](https://docs.aws.amazon.com/AmazonS3/latest/dev/Versioning.html).<br>Handling Replication of Encrypted Objects<br>By default, Amazon S3 doesn't replicate objects that are stored at rest using server-side encryption with KMS keys. To replicate Amazon Web Services KMS-encrypted objects, add the following: `SourceSelectionCriteria`, `SseKmsEncryptedObjects`, `Status`, `EncryptionConfiguration`, and `ReplicaKmsKeyID`. For information about replication configuration, see [Replicating Objects Created with SSE Using KMS keys](https://docs.aws.amazon.com/AmazonS3/latest/dev/replication-config-for-kms-objects.html).<br>For information on `PutBucketReplication` errors, see [List of replication-related error codes](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#ReplicationErrorCodeList)<br>Permissions<br>To create a `PutBucketReplication` request, you must have `s3:PutReplicationConfiguration` permissions for the bucket.<br>By default, a resource owner, in this case the Amazon Web Services account that created the bucket, can perform this operation. The resource owner can also grant others permissions to perform the operation. For more information about permissions, see [Specifying Permissions in a Policy](https://docs.aws.amazon.com/AmazonS3/latest/dev/using-with-s3-actions.html) and [Managing Access Permissions to Your Amazon S3 Resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-access-control.html).<br>Note:<br>To perform this operation, the user or role performing the action must have the [iam:PassRole](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html) permission.<br>The following operations are related to `PutBucketReplication`:<br>- [GetBucketReplication](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketReplication.html)<br>- [DeleteBucketReplication](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketReplication.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `PUT /{Bucket}?replication` (success 200)
- CLI: `aws s3api put-bucket-replication`
- boto3: `put_bucket_replication` (client `s3`)
- IAM actions: `s3:PutReplicationConfiguration`, `iam:PassRole`

Request (`PutBucketReplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The name of the bucket |
| `ContentMD5` | string | header `Content-MD5` | no |  | The Base64 encoded 128-bit `MD5` digest of the data. You must use this header as a message integrity check to verify that the request body was not corrupted in transit. For more information, see [RFC 1864](http://www.ietf.org/rfc/rfc1864.txt).<br>For requests made using the Amazon Web Services Command Line Interface (CLI) or Amazon Web Services SDKs, this field is calculated automatically. |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | header `x-amz-sdk-checksum-algorithm` | no |  | Indicates the algorithm used to create the checksum for the request when you use the SDK. This header will not provide any additional functionality if you don't use the SDK. When you send this header, there must be a corresponding `x-amz-checksum` or `x-amz-trailer` header sent. Otherwise, Amazon S3 fails the request with the HTTP status code `400 Bad Request`. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide.<br>If you provide an individual checksum, Amazon S3 ignores any provided `ChecksumAlgorithm` parameter. |
| `ReplicationConfiguration` | [ReplicationConfiguration](shapes-2.md#replicationconfiguration) | payload | yes |  |  |
| `Token` | string | header `x-amz-bucket-object-lock-token` | no |  | A token to allow Object Lock to be enabled for an existing bucket. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response: none

Example from the model (`smithy.api#examples` of `PutBucketReplication`, lines 43671-43690 of the model file, verbatim): Set replication configuration on a bucket

```json
          {
            "title": "Set replication configuration on a bucket",
            "documentation": "The following example sets replication configuration on a bucket.",
            "input": {
              "Bucket": "examplebucket",
              "ReplicationConfiguration": {
                "Role": "arn:aws:iam::123456789012:role/examplerole",
                "Rules": [
                  {
                    "Prefix": "",
                    "Status": "Enabled",
                    "Destination": {
                      "Bucket": "arn:aws:s3:::destinationbucket",
                      "StorageClass": "STANDARD"
                    }
                  }
                ]
              }
            }
          }
```

### `PutBucketRequestPayment`

- Note:<br>This operation is not supported for directory buckets.<br>Sets the request payment configuration for a bucket. By default, the bucket owner pays for downloads from the bucket. This configuration parameter enables the bucket owner (only) to specify that the person requesting the download will be charged for the download. For more information, see [Requester Pays Buckets](https://docs.aws.amazon.com/AmazonS3/latest/dev/RequesterPaysBuckets.html).<br>The following operations are related to `PutBucketRequestPayment`:<br>- [CreateBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html)<br>- [GetBucketRequestPayment](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketRequestPayment.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `PUT /{Bucket}?requestPayment` (success 200)
- CLI: `aws s3api put-bucket-request-payment`
- boto3: `put_bucket_request_payment` (client `s3`)
- IAM actions: `s3:PutBucketRequestPayment`

Request (`PutBucketRequestPaymentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The bucket name. |
| `ContentMD5` | string | header `Content-MD5` | no |  | The Base64 encoded 128-bit `MD5` digest of the data. You must use this header as a message integrity check to verify that the request body was not corrupted in transit. For more information, see [RFC 1864](http://www.ietf.org/rfc/rfc1864.txt).<br>For requests made using the Amazon Web Services Command Line Interface (CLI) or Amazon Web Services SDKs, this field is calculated automatically. |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | header `x-amz-sdk-checksum-algorithm` | no |  | Indicates the algorithm used to create the checksum for the request when you use the SDK. This header will not provide any additional functionality if you don't use the SDK. When you send this header, there must be a corresponding `x-amz-checksum` or `x-amz-trailer` header sent. Otherwise, Amazon S3 fails the request with the HTTP status code `400 Bad Request`. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide.<br>If you provide an individual checksum, Amazon S3 ignores any provided `ChecksumAlgorithm` parameter. |
| `RequestPaymentConfiguration` | [RequestPaymentConfiguration](shapes-2.md#requestpaymentconfiguration) | payload | yes |  | Container for Payer. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response: none

Example from the model (`smithy.api#examples` of `PutBucketRequestPayment`, lines 43774-43783 of the model file, verbatim): Set request payment configuration on a bucket.

```json
          {
            "title": "Set request payment configuration on a bucket.",
            "documentation": "The following example sets request payment configuration on a bucket so that person requesting the download is charged.",
            "input": {
              "Bucket": "examplebucket",
              "RequestPaymentConfiguration": {
                "Payer": "Requester"
              }
            }
          }
```

### `PutBucketTagging`

- Note:<br>This operation is not supported for directory buckets.<br>Sets the tags for a general purpose bucket if attribute based access control (ABAC) is not enabled for the bucket. When you [enable ABAC for a general purpose bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/buckets-tagging-enable-abac.html), you can no longer use this operation for that bucket and must use the [TagResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_TagResource.html) or [UntagResource](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_UntagResource.html) operations instead.<br>Use tags to organize your Amazon Web Services bill to reflect your own cost structure. To do this, sign up to get your Amazon Web Services account bill with tag key values included. Then, to see the cost of combined resources, organize your billing information according to resources with the same tag key values. For example, you can tag several resources with a specific application name, and then organize your billing information to see the total cost of that application across several services. For more information, see [Cost Allocation and Tagging](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html) and [Using Cost Allocation in Amazon S3 Bucket Tags](https://docs.aws.amazon.com/AmazonS3/latest/userguide/CostAllocTagging.html).<br>Note:<br>When this operation sets the tags for a bucket, it will overwrite any current tags the bucket already has. You cannot use this operation to add tags to an existing list of tags.<br>To use this operation, you must have permissions to perform the `s3:PutBucketTagging` action. The bucket owner has this permission by default and can grant this permission to others. For more information about permissions, see [Permissions Related to Bucket Subresource Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-with-s3-actions.html#using-with-s3-actions-related-to-bucket-subresources) and [Managing Access Permissions to Your Amazon S3 Resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-access-control.html).<br>`PutBucketTagging` has the following special errors. For more Amazon S3 errors see, [Error Responses](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html).<br>- `InvalidTag` - The tag provided was not a valid tag. This error can occur if the tag did not pass input validation. For more information, see [Using Cost Allocation in Amazon S3 Bucket Tags](https://docs.aws.amazon.com/AmazonS3/latest/userguide/CostAllocTagging.html).<br>- `MalformedXML` - The XML provided does not match the schema.<br>- `OperationAborted` - A conflicting conditional action is currently in progress against this resource. Please try again.<br>- `InternalError` - The service was unable to apply the provided tag to the bucket.<br>The following operations are related to `PutBucketTagging`:<br>- [GetBucketTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketTagging.html)<br>- [DeleteBucketTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketTagging.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `PUT /{Bucket}?tagging` (success 200)
- CLI: `aws s3api put-bucket-tagging`
- boto3: `put_bucket_tagging` (client `s3`)
- IAM actions: `s3:PutBucketTagging`

Request (`PutBucketTaggingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The bucket name. |
| `ContentMD5` | string | header `Content-MD5` | no |  | The Base64 encoded 128-bit `MD5` digest of the data. You must use this header as a message integrity check to verify that the request body was not corrupted in transit. For more information, see [RFC 1864](http://www.ietf.org/rfc/rfc1864.txt).<br>For requests made using the Amazon Web Services Command Line Interface (CLI) or Amazon Web Services SDKs, this field is calculated automatically. |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | header `x-amz-sdk-checksum-algorithm` | no |  | Indicates the algorithm used to create the checksum for the request when you use the SDK. This header will not provide any additional functionality if you don't use the SDK. When you send this header, there must be a corresponding `x-amz-checksum` or `x-amz-trailer` header sent. Otherwise, Amazon S3 fails the request with the HTTP status code `400 Bad Request`. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide.<br>If you provide an individual checksum, Amazon S3 ignores any provided `ChecksumAlgorithm` parameter. |
| `Tagging` | [Tagging](shapes-2.md#tagging) | payload | yes |  | Container for the `TagSet` and `Tag` elements. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response: none

Example from the model (`smithy.api#examples` of `PutBucketTagging`, lines 43861-43879 of the model file, verbatim): Set tags on a bucket

```json
          {
            "title": "Set tags on a bucket",
            "documentation": "The following example sets tags on a bucket. Any existing tags are replaced.",
            "input": {
              "Bucket": "examplebucket",
              "Tagging": {
                "TagSet": [
                  {
                    "Key": "Key1",
                    "Value": "Value1"
                  },
                  {
                    "Key": "Key2",
                    "Value": "Value2"
                  }
                ]
              }
            }
          }
```

### `PutBucketVersioning`

- Note:<br>This operation is not supported for directory buckets.<br>Note:<br>When you enable versioning on a bucket for the first time, it might take a short amount of time for the change to be fully propagated. While this change is propagating, you might encounter intermittent `HTTP 404 NoSuchKey` errors for requests to objects created or updated after enabling versioning. We recommend that you wait for 15 minutes after enabling versioning before issuing write operations (`PUT` or `DELETE`) on objects in the bucket.<br>Sets the versioning state of an existing bucket.<br>You can set the versioning state with one of the following values:<br>Enabled—Enables versioning for the objects in the bucket. All objects added to the bucket receive a unique version ID.<br>Suspended—Disables versioning for the objects in the bucket. All objects added to the bucket receive the version ID null.<br>If the versioning state has never been set on a bucket, it has no versioning state; a [GetBucketVersioning](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketVersioning.html) request does not return a versioning state value.<br>In order to enable MFA Delete, you must be the bucket owner. If you are the bucket owner and want to enable MFA Delete in the bucket versioning configuration, you must include the `x-amz-mfa request` header and the `Status` and the `MfaDelete` request elements in a request to set the versioning state of the bucket.<br>Important:<br>If you have an object expiration lifecycle configuration in your non-versioned bucket and you want to maintain the same permanent delete behavior when you enable versioning, you must add a noncurrent expiration policy. The noncurrent expiration lifecycle configuration will manage the deletes of the noncurrent object versions in the version-enabled bucket. (A version-enabled bucket maintains one current and zero or more noncurrent object versions.) For more information, see [Lifecycle and Versioning](https://docs.aws.amazon.com/AmazonS3/latest/dev/object-lifecycle-mgmt.html#lifecycle-and-other-bucket-config).<br>The following operations are related to `PutBucketVersioning`:<br>- [CreateBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html)<br>- [DeleteBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucket.html)<br>- [GetBucketVersioning](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketVersioning.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `PUT /{Bucket}?versioning` (success 200)
- CLI: `aws s3api put-bucket-versioning`
- boto3: `put_bucket_versioning` (client `s3`)
- IAM actions: `s3:PutBucketVersioning`, `s3-outposts:PutBucketVersioning`

Request (`PutBucketVersioningRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The bucket name. |
| `ContentMD5` | string | header `Content-MD5` | no |  | >The Base64 encoded 128-bit `MD5` digest of the data. You must use this header as a message integrity check to verify that the request body was not corrupted in transit. For more information, see [RFC 1864](http://www.ietf.org/rfc/rfc1864.txt).<br>For requests made using the Amazon Web Services Command Line Interface (CLI) or Amazon Web Services SDKs, this field is calculated automatically. |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | header `x-amz-sdk-checksum-algorithm` | no |  | Indicates the algorithm used to create the checksum for the request when you use the SDK. This header will not provide any additional functionality if you don't use the SDK. When you send this header, there must be a corresponding `x-amz-checksum` or `x-amz-trailer` header sent. Otherwise, Amazon S3 fails the request with the HTTP status code `400 Bad Request`. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide.<br>If you provide an individual checksum, Amazon S3 ignores any provided `ChecksumAlgorithm` parameter. |
| `MFA` | string | header `x-amz-mfa` | no |  | The concatenation of the authentication device's serial number, a space, and the value that is displayed on your authentication device. The serial number is the number that uniquely identifies the MFA device. For physical MFA devices, this is the unique serial number that's provided with the device. For virtual MFA devices, the serial number is the device ARN. For more information, see [Enabling versioning on buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/manage-versioning-examples.html) and [Configuring MFA delete](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiFactorAuthenticationDelete.html) in the Amazon Simple Storage Service User Guide. |
| `VersioningConfiguration` | [VersioningConfiguration](shapes-2.md#versioningconfiguration) | payload | yes |  | Container for setting the versioning state. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response: none

Example from the model (`smithy.api#examples` of `PutBucketVersioning`, lines 43957-43967 of the model file, verbatim): Set versioning configuration on a bucket

```json
          {
            "title": "Set versioning configuration on a bucket",
            "documentation": "The following example sets versioning configuration on bucket. The configuration enables versioning on the bucket.",
            "input": {
              "Bucket": "examplebucket",
              "VersioningConfiguration": {
                "MFADelete": "Disabled",
                "Status": "Enabled"
              }
            }
          }
```

### `PutBucketWebsite`

- Note:<br>This operation is not supported for directory buckets.<br>Sets the configuration of the website that is specified in the `website` subresource. To configure a bucket as a website, you can add this subresource on the bucket with website configuration information such as the file name of the index document and any redirect rules. For more information, see [Hosting Websites on Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/dev/WebsiteHosting.html).<br>This PUT action requires the `S3:PutBucketWebsite` permission. By default, only the bucket owner can configure the website attached to a bucket; however, bucket owners can allow other users to set the website configuration by writing a bucket policy that grants them the `S3:PutBucketWebsite` permission.<br>To redirect all website requests sent to the bucket's website endpoint, you add a website configuration with the following elements. Because all requests are sent to another website, you don't need to provide index document name for the bucket.<br>- `WebsiteConfiguration`<br>- `RedirectAllRequestsTo`<br>- `HostName`<br>- `Protocol`<br>If you want granular control over redirects, you can use the following elements to add routing rules that describe conditions for redirecting requests and information about the redirect destination. In this case, the website configuration must provide an index document for the bucket, because some requests might not be redirected.<br>- `WebsiteConfiguration`<br>- `IndexDocument`<br>- `Suffix`<br>- `ErrorDocument`<br>- `Key`<br>- `RoutingRules`<br>- `RoutingRule`<br>- `Condition`<br>- `HttpErrorCodeReturnedEquals`<br>- `KeyPrefixEquals`<br>- `Redirect`<br>- `Protocol`<br>- `HostName`<br>- `ReplaceKeyPrefixWith`<br>- `ReplaceKeyWith`<br>- `HttpRedirectCode`<br>Amazon S3 has a limitation of 50 routing rules per website configuration. If you require more than 50 routing rules, you can use object redirect. For more information, see [Configuring an Object Redirect](https://docs.aws.amazon.com/AmazonS3/latest/dev/how-to-page-redirect.html) in the Amazon S3 User Guide.<br>The maximum request length is limited to 128 KB.<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `PUT /{Bucket}?website` (success 200)
- CLI: `aws s3api put-bucket-website`
- boto3: `put_bucket_website` (client `s3`)
- IAM actions: `s3:PutBucketWebsite`

Request (`PutBucketWebsiteRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Bucket` | string | uri | yes |  | The bucket name. |
| `ContentMD5` | string | header `Content-MD5` | no |  | The Base64 encoded 128-bit `MD5` digest of the data. You must use this header as a message integrity check to verify that the request body was not corrupted in transit. For more information, see [RFC 1864](http://www.ietf.org/rfc/rfc1864.txt).<br>For requests made using the Amazon Web Services Command Line Interface (CLI) or Amazon Web Services SDKs, this field is calculated automatically. |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | header `x-amz-sdk-checksum-algorithm` | no |  | Indicates the algorithm used to create the checksum for the request when you use the SDK. This header will not provide any additional functionality if you don't use the SDK. When you send this header, there must be a corresponding `x-amz-checksum` or `x-amz-trailer` header sent. Otherwise, Amazon S3 fails the request with the HTTP status code `400 Bad Request`. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide.<br>If you provide an individual checksum, Amazon S3 ignores any provided `ChecksumAlgorithm` parameter. |
| `WebsiteConfiguration` | [WebsiteConfiguration](shapes-2.md#websiteconfiguration) | payload | yes |  | Container for the request. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response: none

Example from the model (`smithy.api#examples` of `PutBucketWebsite`, lines 44052-44067 of the model file, verbatim): Set website configuration on a bucket

```json
          {
            "title": "Set website configuration on a bucket",
            "documentation": "The following example adds website configuration to a bucket.",
            "input": {
              "Bucket": "examplebucket",
              "ContentMD5": "",
              "WebsiteConfiguration": {
                "IndexDocument": {
                  "Suffix": "index.html"
                },
                "ErrorDocument": {
                  "Key": "error.html"
                }
              }
            }
          }
```

### `PutObject`

- Important:<br>End of support notice: As of October 1, 2025, Amazon S3 has discontinued support for Email Grantee Access Control Lists (ACLs). If you attempt to use an Email Grantee ACL in a request after October 1, 2025, the request will receive an `HTTP 405` (Method Not Allowed) error.<br>This change affects the following Amazon Web Services Regions: US East (N. Virginia), US West (N. California), US West (Oregon), Asia Pacific (Singapore), Asia Pacific (Sydney), Asia Pacific (Tokyo), Europe (Ireland), and South America (São Paulo).<br>Adds an object to a bucket.<br>Note:<br>- Amazon S3 never adds partial objects; if you receive a success response, Amazon S3 added the entire object to the bucket. You cannot use `PutObject` to only update a single piece of metadata for an existing object. You must put the entire object with updated metadata if you want to update some values.<br>- If your bucket uses the bucket owner enforced setting for Object Ownership, ACLs are disabled and no longer affect permissions. All objects written to the bucket by any account will be owned by the bucket owner.<br>- Directory buckets - For directory buckets, you must make requests for this API operation to the Zonal endpoint. These endpoints support virtual-hosted-style requests in the format `https://amzn-s3-demo-bucket.s3express-zone-id.region-code.amazonaws.com/key-name`. Path-style requests are not supported. For more information about endpoints in Availability Zones, see [Regional and Zonal endpoints for directory buckets in Availability Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/endpoint-directory-buckets-AZ.html) in the Amazon S3 User Guide. For more information about endpoints in Local Zones, see [Concepts for directory buckets in Local Zones](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-lzs-for-directory-buckets.html) in the Amazon S3 User Guide.<br>Amazon S3 is a distributed system. If it receives multiple write requests for the same object simultaneously, it overwrites all but the last object written. However, Amazon S3 provides features that can modify this behavior:<br>- S3 Object Lock - To prevent objects from being deleted or overwritten, you can use [Amazon S3 Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) in the Amazon S3 User Guide.<br>Note:<br>This functionality is not supported for directory buckets.<br>- If-None-Match - Uploads the object only if the object key name does not already exist in the specified bucket. Otherwise, Amazon S3 returns a `412 Precondition Failed` error. If a conflicting operation occurs during the upload, S3 returns a `409 ConditionalRequestConflict` response. On a 409 failure, retry the upload.<br>Expects the \* character (asterisk).<br>For more information, see [Add preconditions to S3 operations with conditional requests](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-requests.html) in the Amazon S3 User Guide or [RFC 7232](https://datatracker.ietf.org/doc/rfc7232/).<br>Note:<br>This functionality is not supported for S3 on Outposts.<br>- S3 Versioning - When you enable versioning for a bucket, if Amazon S3 receives multiple write requests for the same object simultaneously, it stores all versions of the objects. For each write request that is made to the same object, Amazon S3 automatically generates a unique version ID of that object being stored in Amazon S3. You can retrieve, replace, or delete any version of the object. For more information about versioning, see [Adding Objects to Versioning-Enabled Buckets](https://docs.aws.amazon.com/AmazonS3/latest/dev/AddingObjectstoVersioningEnabledBuckets.html) in the Amazon S3 User Guide. For information about returning the versioning state of a bucket, see [GetBucketVersioning](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketVersioning.html).<br>Note:<br>This functionality is not supported for directory buckets.<br>Permissions<br>- General purpose bucket permissions - The following permissions are required in your policies when your `PutObject` request includes specific headers.<br>- `s3:PutObject` - To successfully complete the `PutObject` request, you must always have the `s3:PutObject` permission on a bucket to add an object to it.<br>- `s3:PutObjectAcl` - To successfully change the objects ACL of your `PutObject` request, you must have the `s3:PutObjectAcl`.<br>- `s3:PutObjectTagging` - To successfully set the tag-set with your `PutObject` request, you must have the `s3:PutObjectTagging`.<br>- Directory bucket permissions - To grant access to this API operation on a directory bucket, we recommend that you use the [`CreateSession`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateSession.html) API operation for session-based authorization. Specifically, you grant the `s3express:CreateSession` permission to the directory bucket in a bucket policy or an IAM identity-based policy. Then, you make the `CreateSession` API call on the bucket to obtain a session token. With the session token in your request header, you can make API requests to this operation. After the session token expires, you make another `CreateSession` API call to generate a new session token for use. Amazon Web Services CLI or SDKs create session and refresh the session token automatically to avoid service interruptions when a session expires. For more information about authorization, see [`CreateSession`](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateSession.html).<br>If the object is encrypted with SSE-KMS, you must also have the `kms:GenerateDataKey` and `kms:Decrypt` permissions in IAM identity-based policies and KMS key policies for the KMS key.<br>Data integrity with Content-MD5<br>- General purpose bucket - To ensure that data is not corrupted traversing the network, use the `Content-MD5` header. When you use this header, Amazon S3 checks the object against the provided MD5 value and, if they do not match, Amazon S3 returns an error. Alternatively, when the object's ETag is its MD5 digest, you can calculate the MD5 while putting the object to Amazon S3 and compare the returned ETag to the calculated MD5 value.<br>- Directory bucket - This functionality is not supported for directory buckets.<br>HTTP Host header syntax<br>Directory buckets - The HTTP Host header syntax is `Bucket-name.s3express-zone-id.region-code.amazonaws.com`.<br>Errors<br>- You might receive an `InvalidRequest` error for several reasons. Depending on the reason for the error, you might receive one of the following messages:<br>- Cannot specify both a write offset value and user-defined object metadata for existing objects.<br>- Checksum Type mismatch occurred, expected checksum Type: sha1, actual checksum Type: crc32c.<br>- Request body cannot be empty when 'write offset' is specified.<br>For more information about related Amazon S3 APIs, see the following:<br>- [CopyObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CopyObject.html)<br>- [DeleteObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteObject.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `PUT /{Bucket}/{Key+}?x-id=PutObject` (success 200)
- CLI: `aws s3api put-object`
- boto3: `put_object` (client `s3`)
- IAM actions: `s3:PutObject`, `s3:PutObjectAcl`, `s3:PutObjectLegalHold`, `s3:PutObjectRetention`, `s3:PutObjectTagging`, `s3-object-lambda:PutObject`, `s3-outposts:PutObject`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3express:CreateSession`, `kms:GenerateDataKey`, `kms:Decrypt`

Request (`PutObjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ACL` | [ObjectCannedACL](shapes-2.md#objectcannedacl) | header `x-amz-acl` | no |  | The canned ACL to apply to the object. For more information, see [Canned ACL](https://docs.aws.amazon.com/AmazonS3/latest/dev/acl-overview.html#CannedACL) in the Amazon S3 User Guide.<br>When adding a new object, you can use headers to grant ACL-based permissions to individual Amazon Web Services accounts or to predefined groups defined by Amazon S3. These permissions are then added to the ACL on the object. By default, all objects are private. Only the owner has full access control. For more information, see [Access Control List (ACL) Overview](https://docs.aws.amazon.com/AmazonS3/latest/dev/acl-overview.html) and [Managing ACLs Using the REST API](https://docs.aws.amazon.com/AmazonS3/latest/dev/acl-using-rest-api.html) in the Amazon S3 User Guide.<br>If the bucket that you're uploading objects to uses the bucket owner enforced setting for S3 Object Ownership, ACLs are disabled and no longer affect permissions. Buckets that use this setting only accept PUT requests that don't specify an ACL or PUT requests that specify bucket owner full control ACLs, such as the `bucket-owner-full-control` canned ACL or an equivalent form of this ACL expressed in the XML format. PUT requests that contain other ACLs (for example, custom grants to certain Amazon Web Services accounts) fail and return a `400` error with the error code `AccessControlListNotSupported`. For more information, see [Controlling ownership of objects and disabling ACLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html) in the Amazon S3 User Guide.<br>Note:<br>- This functionality is not supported for directory buckets.<br>- This functionality is not supported for Amazon S3 on Outposts. |
| `Body` | blob | payload | no | model default `""` | Object data. |
| `Bucket` | string | uri | yes |  | The bucket name to which the PUT action was initiated.<br>Directory buckets - When you use this operation with a directory bucket, you must use virtual-hosted-style requests in the format `Bucket-name.s3express-zone-id.region-code.amazonaws.com`. Path-style requests are not supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must follow the format `bucket-base-name--zone-id--x-s3` (for example, `amzn-s3-demo-bucket--usw2-az1--x-s3`). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the Amazon S3 User Guide.<br>Access points - When you use this action with an access point for general purpose buckets, you must provide the alias of the access point in place of the bucket name or specify the access point ARN. When you use this action with an access point for directory buckets, you must provide the access point name in place of the bucket name. When using the access point ARN, you must direct requests to the access point hostname. The access point hostname takes the form AccessPointName-AccountId.s3-accesspoint.Region.amazonaws.com. When using this action with an access point through the Amazon Web Services SDKs, you provide the access point ARN in place of the bucket name. For more information about access point ARNs, see [Using access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-access-points.html) in the Amazon S3 User Guide.<br>Note:<br>Object Lambda access points are not supported by directory buckets.<br>S3 on Outposts - When you use this action with S3 on Outposts, you must direct requests to the S3 on Outposts hostname. The S3 on Outposts hostname takes the form `AccessPointName-AccountId.outpostID.s3-outposts.Region.amazonaws.com`. When you use this action with S3 on Outposts, the destination bucket must be the Outposts access point ARN or the access point alias. For more information about S3 on Outposts, see [What is S3 on Outposts?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the Amazon S3 User Guide. |
| `CacheControl` | string | header `Cache-Control` | no |  | Can be used to specify caching behavior along the request/reply chain. For more information, see [http://www.w3.org/Protocols/rfc2616/rfc2616-sec14.html#sec14.9](http://www.w3.org/Protocols/rfc2616/rfc2616-sec14.html#sec14.9). |
| `ContentDisposition` | string | header `Content-Disposition` | no |  | Specifies presentational information for the object. For more information, see [https://www.rfc-editor.org/rfc/rfc6266#section-4](https://www.rfc-editor.org/rfc/rfc6266#section-4). |
| `ContentEncoding` | string | header `Content-Encoding` | no |  | Specifies what content encodings have been applied to the object and thus what decoding mechanisms must be applied to obtain the media-type referenced by the Content-Type header field. For more information, see [https://www.rfc-editor.org/rfc/rfc9110.html#field.content-encoding](https://www.rfc-editor.org/rfc/rfc9110.html#field.content-encoding). |
| `ContentLanguage` | string | header `Content-Language` | no |  | The language the content is in. |
| `ContentLength` | long | header `Content-Length` | no |  | Size of the body in bytes. This parameter is useful when the size of the body cannot be determined automatically. For more information, see [https://www.rfc-editor.org/rfc/rfc9110.html#name-content-length](https://www.rfc-editor.org/rfc/rfc9110.html#name-content-length). |
| `ContentMD5` | string | header `Content-MD5` | no |  | The Base64 encoded 128-bit `MD5` digest of the message (without the headers) according to RFC 1864. This header can be used as a message integrity check to verify that the data is the same data that was originally sent. Although it is optional, we recommend using the Content-MD5 mechanism as an end-to-end integrity check. For more information about REST request authentication, see [REST Authentication](https://docs.aws.amazon.com/AmazonS3/latest/dev/RESTAuthentication.html).<br>Note:<br>The `Content-MD5` or `x-amz-sdk-checksum-algorithm` header is required for any request to upload an object with a retention period configured using Amazon S3 Object Lock. For more information, see [Uploading objects to an Object Lock enabled bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock-managing.html#object-lock-put-object) in the Amazon S3 User Guide.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ContentType` | string | header `Content-Type` | no |  | A standard MIME type describing the format of the contents. For more information, see [https://www.rfc-editor.org/rfc/rfc9110.html#name-content-type](https://www.rfc-editor.org/rfc/rfc9110.html#name-content-type). |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | header `x-amz-sdk-checksum-algorithm` | no |  | Indicates the algorithm used to create the checksum for the object when you use the SDK. This header will not provide any additional functionality if you don't use the SDK. When you send this header, there must be a corresponding `x-amz-checksum-algorithm` or `x-amz-trailer` header sent. Otherwise, Amazon S3 fails the request with the HTTP status code `400 Bad Request`.<br>For the `x-amz-checksum-algorithm` header, replace `algorithm` with the supported algorithm from the following list:<br>- `CRC32`<br>- `CRC32C`<br>- `CRC64NVME`<br>- `MD5`<br>- `SHA1`<br>- `SHA256`<br>- `SHA512`<br>- `XXHASH3`<br>- `XXHASH64`<br>- `XXHASH128`<br>For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide.<br>If the individual checksum value you provide through `x-amz-checksum-algorithm` doesn't match the checksum algorithm you set through `x-amz-sdk-checksum-algorithm`, Amazon S3 fails the request with a `BadDigest` error.<br>Note:<br>The `Content-MD5` or `x-amz-sdk-checksum-algorithm` header is required for any request to upload an object with a retention period configured using Amazon S3 Object Lock. For more information, see [Uploading objects to an Object Lock enabled bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock-managing.html#object-lock-put-object) in the Amazon S3 User Guide.<br>For directory buckets, when you use Amazon Web Services SDKs, `CRC32` is the default checksum algorithm that's used for performance. |
| `ChecksumCRC32` | string | header `x-amz-checksum-crc32` | no |  | This header can be used as a data integrity check to verify that the data received is the same data that was originally sent. This header specifies the Base64 encoded, 32-bit `CRC32` checksum of the object. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumCRC32C` | string | header `x-amz-checksum-crc32c` | no |  | This header can be used as a data integrity check to verify that the data received is the same data that was originally sent. This header specifies the Base64 encoded, 32-bit `CRC32C` checksum of the object. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumCRC64NVME` | string | header `x-amz-checksum-crc64nvme` | no |  | This header can be used as a data integrity check to verify that the data received is the same data that was originally sent. This header specifies the Base64 encoded, 64-bit `CRC64NVME` checksum of the object. The `CRC64NVME` checksum is always a full object checksum. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumSHA1` | string | header `x-amz-checksum-sha1` | no |  | This header can be used as a data integrity check to verify that the data received is the same data that was originally sent. This header specifies the Base64 encoded, 160-bit `SHA1` digest of the object. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumSHA256` | string | header `x-amz-checksum-sha256` | no |  | This header can be used as a data integrity check to verify that the data received is the same data that was originally sent. This header specifies the Base64 encoded, 256-bit `SHA256` digest of the object. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ChecksumSHA512` | string | header `x-amz-checksum-sha512` | no |  | This header can be used as a data integrity check to verify that the data received is the same data that was originally sent. This header specifies the Base64 encoded, 512-bit `SHA512` digest of the object. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumMD5` | string | header `x-amz-checksum-md5` | no |  | This header can be used as a data integrity check to verify that the data received is the same data that was originally sent. This header specifies the Base64 encoded, 128-bit `MD5` digest of the object. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumXXHASH64` | string | header `x-amz-checksum-xxhash64` | no |  | This header can be used as a data integrity check to verify that the data received is the same data that was originally sent. This header specifies the Base64 encoded, 64-bit `XXHASH64` checksum of the object. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumXXHASH3` | string | header `x-amz-checksum-xxhash3` | no |  | This header can be used as a data integrity check to verify that the data received is the same data that was originally sent. This header specifies the Base64 encoded, 64-bit `XXHASH3` checksum of the object. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumXXHASH128` | string | header `x-amz-checksum-xxhash128` | no |  | This header can be used as a data integrity check to verify that the data received is the same data that was originally sent. This header specifies the Base64 encoded, 128-bit `XXHASH128` checksum of the object. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `Expires` | string | header `Expires` | no |  | The date and time at which the object is no longer cacheable. For more information, see [https://www.rfc-editor.org/rfc/rfc7234#section-5.3](https://www.rfc-editor.org/rfc/rfc7234#section-5.3). |
| `IfMatch` | string | header `If-Match` | no |  | Uploads the object only if the ETag (entity tag) value provided during the WRITE operation matches the ETag of the object in S3. If the ETag values do not match, the operation returns a `412 Precondition Failed` error.<br>If a conflicting operation occurs during the upload S3 returns a `409 ConditionalRequestConflict` response. On a 409 failure you should fetch the object's ETag and retry the upload.<br>Expects the ETag value as a string.<br>For more information about conditional requests, see [RFC 7232](https://tools.ietf.org/html/rfc7232), or [Conditional requests](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-requests.html) in the Amazon S3 User Guide. |
| `IfNoneMatch` | string | header `If-None-Match` | no |  | Uploads the object only if the object key name does not already exist in the bucket specified. Otherwise, Amazon S3 returns a `412 Precondition Failed` error.<br>If a conflicting operation occurs during the upload S3 returns a `409 ConditionalRequestConflict` response. On a 409 failure you should retry the upload.<br>Expects the '\*' (asterisk) character.<br>For more information about conditional requests, see [RFC 7232](https://tools.ietf.org/html/rfc7232), or [Conditional requests](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-requests.html) in the Amazon S3 User Guide. |
| `GrantFullControl` | string | header `x-amz-grant-full-control` | no |  | Gives the grantee READ, READ_ACP, and WRITE_ACP permissions on the object.<br>Note:<br>- This functionality is not supported for directory buckets.<br>- This functionality is not supported for Amazon S3 on Outposts. |
| `GrantRead` | string | header `x-amz-grant-read` | no |  | Allows grantee to read the object data and its metadata.<br>Note:<br>- This functionality is not supported for directory buckets.<br>- This functionality is not supported for Amazon S3 on Outposts. |
| `GrantReadACP` | string | header `x-amz-grant-read-acp` | no |  | Allows grantee to read the object ACL.<br>Note:<br>- This functionality is not supported for directory buckets.<br>- This functionality is not supported for Amazon S3 on Outposts. |
| `GrantWriteACP` | string | header `x-amz-grant-write-acp` | no |  | Allows grantee to write the ACL for the applicable object.<br>Note:<br>- This functionality is not supported for directory buckets.<br>- This functionality is not supported for Amazon S3 on Outposts. |
| `Key` | string | uri | yes | length 1.. | Object key for which the PUT action was initiated. |
| `WriteOffsetBytes` | long | header `x-amz-write-offset-bytes` | no |  | Specifies the offset for appending data to existing objects in bytes. The offset must be equal to the size of the existing object being appended to. If no object exists, setting this header to 0 will create a new object.<br>Note:<br>This functionality is only supported for objects in the Amazon S3 Express One Zone storage class in directory buckets. |
| `Metadata` | map<string, string> | headers `x-amz-meta-*` | no |  | A map of metadata to store with the object in S3. |
| `ServerSideEncryption` | [ServerSideEncryption](shapes-2.md#serversideencryption) | header `x-amz-server-side-encryption` | no |  | The server-side encryption algorithm that was used when you store this object in Amazon S3 or Amazon FSx.<br>- General purpose buckets - You have four mutually exclusive options to protect data using server-side encryption in Amazon S3, depending on how you choose to manage the encryption keys. Specifically, the encryption key options are Amazon S3 managed keys (SSE-S3), Amazon Web Services KMS keys (SSE-KMS or DSSE-KMS), and customer-provided keys (SSE-C). Amazon S3 encrypts data with server-side encryption by using Amazon S3 managed keys (SSE-S3) by default. You can optionally tell Amazon S3 to encrypt data at rest by using server-side encryption with other key options. For more information, see [Using Server-Side Encryption](https://docs.aws.amazon.com/AmazonS3/latest/dev/UsingServerSideEncryption.html) in the Amazon S3 User Guide.<br>- Directory buckets - For directory buckets, there are only two supported options for server-side encryption: server-side encryption with Amazon S3 managed keys (SSE-S3) (`AES256`) and server-side encryption with KMS keys (SSE-KMS) (`aws:kms`). We recommend that the bucket's default encryption uses the desired encryption configuration and you don't override the bucket default encryption in your `CreateSession` requests or `PUT` object requests. Then, new objects are automatically encrypted with the desired encryption settings. For more information, see [Protecting data with server-side encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-serv-side-encryption.html) in the Amazon S3 User Guide. For more information about the encryption overriding behaviors in directory buckets, see [Specifying server-side encryption with KMS for new object uploads](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-specifying-kms-encryption.html).<br>In the Zonal endpoint API calls (except [CopyObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CopyObject.html) and [UploadPartCopy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_UploadPartCopy.html)) using the REST API, the encryption request headers must match the encryption settings that are specified in the `CreateSession` request. You can't override the values of the encryption settings (`x-amz-server-side-encryption`, `x-amz-server-side-encryption-aws-kms-key-id`, `x-amz-server-side-encryption-context`, and `x-amz-server-side-encryption-bucket-key-enabled`) that are specified in the `CreateSession` request. You don't need to explicitly specify these encryption settings values in Zonal endpoint API calls, and Amazon S3 will use the encryption settings values from the `CreateSession` request to protect new objects in the directory bucket.<br>Note:<br>When you use the CLI or the Amazon Web Services SDKs, for `CreateSession`, the session token refreshes automatically to avoid service interruptions when a session expires. The CLI or the Amazon Web Services SDKs use the bucket's default encryption configuration for the `CreateSession` request. It's not supported to override the encryption settings values in the `CreateSession` request. So in the Zonal endpoint API calls (except [CopyObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CopyObject.html) and [UploadPartCopy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_UploadPartCopy.html)), the encryption request headers must match the default encryption configuration of the directory bucket.<br>- S3 access points for Amazon FSx - When accessing data stored in Amazon FSx file systems using S3 access points, the only valid server side encryption option is `aws:fsx`. All Amazon FSx file systems have encryption configured by default and are encrypted at rest. Data is automatically encrypted before being written to the file system, and automatically decrypted as it is read. These processes are handled transparently by Amazon FSx. |
| `StorageClass` | [StorageClass](shapes-2.md#storageclass) | header `x-amz-storage-class` | no |  | If you don't specify a storage class, Amazon S3 uses the bucket's default storage class, which is `STANDARD` unless you set a different default. For more information, see [Setting the default storage class for a bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-default-storage-class.html) in the Amazon S3 User Guide. A storage class that you specify on the request takes precedence over the bucket default. The STANDARD storage class provides high durability and high availability. Depending on performance needs, you can specify a different Storage Class. For more information, see [Storage Classes](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage-class-intro.html) in the Amazon S3 User Guide.<br>Note:<br>- Directory buckets only support `EXPRESS_ONEZONE` (the S3 Express One Zone storage class) in Availability Zones and `ONEZONE_IA` (the S3 One Zone-Infrequent Access storage class) in Dedicated Local Zones.<br>- Amazon S3 on Outposts only uses the OUTPOSTS Storage Class. |
| `WebsiteRedirectLocation` | string | header `x-amz-website-redirect-location` | no |  | If the bucket is configured as a website, redirects requests for this object to another object in the same bucket or to an external URL. Amazon S3 stores the value of this header in the object metadata. For information about object metadata, see [Object Key and Metadata](https://docs.aws.amazon.com/AmazonS3/latest/dev/UsingMetadata.html) in the Amazon S3 User Guide.<br>In the following example, the request header sets the redirect to an object (anotherPage.html) in the same bucket:<br>`x-amz-website-redirect-location: /anotherPage.html`<br>In the following example, the request header sets the object redirect to another website:<br>`x-amz-website-redirect-location: http://www.example.com/`<br>For more information about website hosting in Amazon S3, see [Hosting Websites on Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/dev/WebsiteHosting.html) and [How to Configure Website Page Redirects](https://docs.aws.amazon.com/AmazonS3/latest/dev/how-to-page-redirect.html) in the Amazon S3 User Guide.<br>Note:<br>This functionality is not supported for directory buckets. |
| `SSECustomerAlgorithm` | string | header `x-amz-server-side-encryption-customer-algorithm` | no |  | Specifies the algorithm to use when encrypting the object (for example, `AES256`).<br>Note:<br>This functionality is not supported for directory buckets. |
| `SSECustomerKey` | string | header `x-amz-server-side-encryption-customer-key` | no | sensitive | Specifies the customer-provided encryption key for Amazon S3 to use in encrypting data. This value is used to store the object and then it is discarded; Amazon S3 does not store the encryption key. The key must be appropriate for use with the algorithm specified in the `x-amz-server-side-encryption-customer-algorithm` header.<br>Note:<br>This functionality is not supported for directory buckets. |
| `SSECustomerKeyMD5` | string | header `x-amz-server-side-encryption-customer-key-MD5` | no |  | Specifies the 128-bit MD5 digest of the encryption key according to RFC 1321. Amazon S3 uses this header for a message integrity check to ensure that the encryption key was transmitted without error.<br>Note:<br>This functionality is not supported for directory buckets. |
| `SSEKMSKeyId` | string | header `x-amz-server-side-encryption-aws-kms-key-id` | no | sensitive | Specifies the KMS key ID (Key ID, Key ARN, or Key Alias) to use for object encryption. If the KMS key doesn't exist in the same account that's issuing the command, you must use the full Key ARN not the Key ID.<br>General purpose buckets - If you specify `x-amz-server-side-encryption` with `aws:kms` or `aws:kms:dsse`, this header specifies the ID (Key ID, Key ARN, or Key Alias) of the KMS key to use. If you specify `x-amz-server-side-encryption:aws:kms` or `x-amz-server-side-encryption:aws:kms:dsse`, but do not provide `x-amz-server-side-encryption-aws-kms-key-id`, Amazon S3 uses the Amazon Web Services managed key (`aws/s3`) to protect the data.<br>Directory buckets - To encrypt data using SSE-KMS, it's recommended to specify the `x-amz-server-side-encryption` header to `aws:kms`. Then, the `x-amz-server-side-encryption-aws-kms-key-id` header implicitly uses the bucket's default KMS customer managed key ID. If you want to explicitly set the `x-amz-server-side-encryption-aws-kms-key-id` header, it must match the bucket's default customer managed key (using key ID or ARN, not alias). Your SSE-KMS configuration can only support 1 [customer managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-cmk) per directory bucket's lifetime. The [Amazon Web Services managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-cmk) (`aws/s3`) isn't supported. Incorrect key specification results in an HTTP `400 Bad Request` error. |
| `SSEKMSEncryptionContext` | string | header `x-amz-server-side-encryption-context` | no | sensitive | Specifies the Amazon Web Services KMS Encryption Context as an additional encryption context to use for object encryption. The value of this header is a Base64 encoded string of a UTF-8 encoded JSON, which contains the encryption context as key-value pairs. This value is stored as object metadata and automatically gets passed on to Amazon Web Services KMS for future `GetObject` operations on this object.<br>General purpose buckets - This value must be explicitly added during `CopyObject` operations if you want an additional encryption context for your object. For more information, see [Encryption context](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingKMSEncryption.html#encryption-context) in the Amazon S3 User Guide.<br>Directory buckets - You can optionally provide an explicit encryption context value. The value must match the default encryption context - the bucket Amazon Resource Name (ARN). An additional encryption context value is not supported. |
| `BucketKeyEnabled` | boolean | header `x-amz-server-side-encryption-bucket-key-enabled` | no |  | Specifies whether Amazon S3 should use an S3 Bucket Key for object encryption with server-side encryption using Key Management Service (KMS) keys (SSE-KMS).<br>General purpose buckets - Setting this header to `true` causes Amazon S3 to use an S3 Bucket Key for object encryption with SSE-KMS. Also, specifying this header with a PUT action doesn't affect bucket-level settings for S3 Bucket Key.<br>Directory buckets - S3 Bucket Keys are always enabled for `GET` and `PUT` operations in a directory bucket and can’t be disabled. S3 Bucket Keys aren't supported, when you copy SSE-KMS encrypted objects from general purpose buckets to directory buckets, from directory buckets to general purpose buckets, or between directory buckets, through [CopyObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CopyObject.html), [UploadPartCopy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_UploadPartCopy.html), [the Copy operation in Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-objects-Batch-Ops), or [the import jobs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/create-import-job). In this case, Amazon S3 makes a call to KMS every time a copy request is made for a KMS-encrypted object. |
| `RequestPayer` | [RequestPayer](shapes-2.md#requestpayer) | header `x-amz-request-payer` | no |  |  |
| `Tagging` | string | header `x-amz-tagging` | no |  | The tag-set for the object. The tag-set must be encoded as URL Query parameters. (For example, "Key1=Value1")<br>Note:<br>This functionality is not supported for directory buckets. |
| `ObjectLockMode` | [ObjectLockMode](shapes-2.md#objectlockmode) | header `x-amz-object-lock-mode` | no |  | The Object Lock mode that you want to apply to this object.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ObjectLockRetainUntilDate` | timestamp | header `x-amz-object-lock-retain-until-date` | no |  | The date and time when you want this object's Object Lock to expire. Must be formatted as a timestamp parameter.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ObjectLockLegalHoldStatus` | [ObjectLockLegalHoldStatus](shapes-2.md#objectlocklegalholdstatus) | header `x-amz-object-lock-legal-hold` | no |  | Specifies whether a legal hold will be applied to this object. For more information about S3 Object Lock, see [Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/dev/object-lock.html) in the Amazon S3 User Guide.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ObjectLockEventHold` | [ObjectLockEventHold](shapes-2.md#objectlockeventhold) | header `x-amz-object-lock-event-hold` | no |  | Specifies the event hold status to apply to this object. Set to `ON` to enable or `OFF` to disable.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ObjectLockEventHoldDurationDays` | integer | header `x-amz-object-lock-event-hold-duration-days` | no |  | Specifies the event hold duration in days to apply to this object. You cannot specify a duration in both days and years.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ObjectLockEventHoldDurationYears` | integer | header `x-amz-object-lock-event-hold-duration-years` | no |  | Specifies the event hold duration in years to apply to this object. You cannot specify a duration in both days and years.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response (`PutObjectOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Expiration` | string | header `x-amz-expiration` |  | If the expiration is configured for the object (see [PutBucketLifecycleConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketLifecycleConfiguration.html)) in the Amazon S3 User Guide, the response includes this header. It includes the `expiry-date` and `rule-id` key-value pairs that provide information about object expiration. The value of the `rule-id` is URL-encoded.<br>Note:<br>Object expiration information is not returned in directory buckets and this header returns the value "`NotImplemented`" in all responses for directory buckets. |
| `ETag` | string | header `ETag` |  | Entity tag for the uploaded object.<br>General purpose buckets - To ensure that data is not corrupted traversing the network, for objects where the ETag is the MD5 digest of the object, you can calculate the MD5 while putting an object to Amazon S3 and compare the returned ETag to the calculated MD5 value.<br>Directory buckets - The ETag for the object in a directory bucket isn't the MD5 digest of the object. |
| `ChecksumCRC32` | string | header `x-amz-checksum-crc32` |  | The Base64 encoded, 32-bit `CRC32 checksum` of the object. This checksum is only present if the checksum was uploaded with the object. When you use an API operation on an object that was uploaded using multipart uploads, this value may not be a direct checksum value of the full object. Instead, it's a calculation based on the checksum values of each individual part. For more information about how checksums are calculated with multipart uploads, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html#large-object-checksums) in the Amazon S3 User Guide. |
| `ChecksumCRC32C` | string | header `x-amz-checksum-crc32c` |  | The Base64 encoded, 32-bit `CRC32C` checksum of the object. This checksum is only present if the checksum was uploaded with the object. When you use an API operation on an object that was uploaded using multipart uploads, this value may not be a direct checksum value of the full object. Instead, it's a calculation based on the checksum values of each individual part. For more information about how checksums are calculated with multipart uploads, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html#large-object-checksums) in the Amazon S3 User Guide. |
| `ChecksumCRC64NVME` | string | header `x-amz-checksum-crc64nvme` |  | The Base64 encoded, 64-bit `CRC64NVME` checksum of the object. This header is present if the object was uploaded with the `CRC64NVME` checksum algorithm, or if it was uploaded without a checksum (and Amazon S3 added the default checksum, `CRC64NVME`, to the uploaded object). For more information about how checksums are calculated with multipart uploads, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumSHA1` | string | header `x-amz-checksum-sha1` |  | The Base64 encoded, 160-bit `SHA1` digest of the object. This checksum is only present if the checksum was uploaded with the object. When you use the API operation on an object that was uploaded using multipart uploads, this value may not be a direct checksum value of the full object. Instead, it's a calculation based on the checksum values of each individual part. For more information about how checksums are calculated with multipart uploads, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html#large-object-checksums) in the Amazon S3 User Guide. |
| `ChecksumSHA256` | string | header `x-amz-checksum-sha256` |  | The Base64 encoded, 256-bit `SHA256` digest of the object. This checksum is only present if the checksum was uploaded with the object. When you use an API operation on an object that was uploaded using multipart uploads, this value may not be a direct checksum value of the full object. Instead, it's a calculation based on the checksum values of each individual part. For more information about how checksums are calculated with multipart uploads, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html#large-object-checksums) in the Amazon S3 User Guide. |
| `ChecksumSHA512` | string | header `x-amz-checksum-sha512` |  | The Base64 encoded, 512-bit `SHA512` digest of the object. This header is present if the object was uploaded with the `SHA512` checksum algorithm. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumMD5` | string | header `x-amz-checksum-md5` |  | The Base64 encoded, 128-bit `MD5` digest of the object. This header is present if the object was uploaded with the `MD5` checksum algorithm. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumXXHASH64` | string | header `x-amz-checksum-xxhash64` |  | The Base64 encoded, 64-bit `XXHASH64` checksum of the object. This header is present if the object was uploaded with the `XXHASH64` checksum algorithm. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumXXHASH3` | string | header `x-amz-checksum-xxhash3` |  | The Base64 encoded, 64-bit `XXHASH3` checksum of the object. This header is present if the object was uploaded with the `XXHASH3` checksum algorithm. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumXXHASH128` | string | header `x-amz-checksum-xxhash128` |  | The Base64 encoded, 128-bit `XXHASH128` checksum of the object. This header is present if the object was uploaded with the `XXHASH128` checksum algorithm. For more information, see [Checking object integrity in the Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html). |
| `ChecksumType` | [ChecksumType](shapes-1.md#checksumtype) | header `x-amz-checksum-type` |  | This header specifies the checksum type of the object, which determines how part-level checksums are combined to create an object-level checksum for multipart objects. For `PutObject` uploads, the checksum type is always `FULL_OBJECT`. You can use this header as a data integrity check to verify that the checksum type that is received is the same checksum that was specified. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide. |
| `ServerSideEncryption` | [ServerSideEncryption](shapes-2.md#serversideencryption) | header `x-amz-server-side-encryption` |  | The server-side encryption algorithm used when you store this object in Amazon S3 or Amazon FSx.<br>Note:<br>When accessing data stored in Amazon FSx file systems using S3 access points, the only valid server side encryption option is `aws:fsx`. |
| `VersionId` | string | header `x-amz-version-id` |  | Version ID of the object.<br>If you enable versioning for a bucket, Amazon S3 automatically generates a unique version ID for the object being stored. Amazon S3 returns this ID in the response. When you enable versioning for a bucket, if Amazon S3 receives multiple write requests for the same object simultaneously, it stores all of the objects. For more information about versioning, see [Adding Objects to Versioning-Enabled Buckets](https://docs.aws.amazon.com/AmazonS3/latest/dev/AddingObjectstoVersioningEnabledBuckets.html) in the Amazon S3 User Guide. For information about returning the versioning state of a bucket, see [GetBucketVersioning](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketVersioning.html).<br>Note:<br>This functionality is not supported for directory buckets. |
| `SSECustomerAlgorithm` | string | header `x-amz-server-side-encryption-customer-algorithm` |  | If server-side encryption with a customer-provided encryption key was requested, the response will include this header to confirm the encryption algorithm that's used.<br>Note:<br>This functionality is not supported for directory buckets. |
| `SSECustomerKeyMD5` | string | header `x-amz-server-side-encryption-customer-key-MD5` |  | If server-side encryption with a customer-provided encryption key was requested, the response will include this header to provide the round-trip message integrity verification of the customer-provided encryption key.<br>Note:<br>This functionality is not supported for directory buckets. |
| `SSEKMSKeyId` | string | header `x-amz-server-side-encryption-aws-kms-key-id` | sensitive | If present, indicates the ID of the KMS key that was used for object encryption. |
| `SSEKMSEncryptionContext` | string | header `x-amz-server-side-encryption-context` | sensitive | If present, indicates the Amazon Web Services KMS Encryption Context to use for object encryption. The value of this header is a Base64 encoded string of a UTF-8 encoded JSON, which contains the encryption context as key-value pairs. This value is stored as object metadata and automatically gets passed on to Amazon Web Services KMS for future `GetObject` operations on this object. |
| `BucketKeyEnabled` | boolean | header `x-amz-server-side-encryption-bucket-key-enabled` |  | Indicates whether the uploaded object uses an S3 Bucket Key for server-side encryption with Key Management Service (KMS) keys (SSE-KMS). |
| `Size` | long | header `x-amz-object-size` |  | The size of the object in bytes. This value is only be present if you append to an object.<br>Note:<br>This functionality is only supported for objects in the Amazon S3 Express One Zone storage class in directory buckets. |
| `RequestCharged` | [RequestCharged](shapes-2.md#requestcharged) | header `x-amz-request-charged` |  |  |

Errors: [`EncryptionTypeMismatch`](shapes-1.md#encryptiontypemismatch), [`InvalidRequest`](shapes-1.md#invalidrequest), [`InvalidWriteOffset`](shapes-1.md#invalidwriteoffset), [`TooManyParts`](shapes-2.md#toomanyparts)

Example from the model (`smithy.api#examples` of `PutObject`, lines 44158-44170 of the model file, verbatim): To create an object.

```json
          {
            "title": "To create an object.",
            "documentation": "The following example creates an object. If the bucket is versioning enabled, S3 returns version ID in response.",
            "input": {
              "Body": "filetoupload",
              "Bucket": "examplebucket",
              "Key": "objectkey"
            },
            "output": {
              "VersionId": "Bvq0EDKxOcXLJXNo_Lkz37eM3R4pfzyQ",
              "ETag": "\"6805f2cfc46c0f04559748bb039d69ae\""
            }
          },
```

Example from the model (`smithy.api#examples` of `PutObject`, lines 44171-44186 of the model file, verbatim): To upload an object (specify optional headers)

```json
          {
            "title": "To upload an object (specify optional headers)",
            "documentation": "The following example uploads an object. The request specifies optional request headers to directs S3 to use specific storage class and use server-side encryption.",
            "input": {
              "Body": "HappyFace.jpg",
              "Bucket": "examplebucket",
              "Key": "HappyFace.jpg",
              "ServerSideEncryption": "AES256",
              "StorageClass": "STANDARD_IA"
            },
            "output": {
              "VersionId": "CG612hodqujkf8FaaNfp8U..FIhLROcp",
              "ETag": "\"6805f2cfc46c0f04559748bb039d69ae\"",
              "ServerSideEncryption": "AES256"
            }
          },
```

Example from the model (`smithy.api#examples` of `PutObject`, lines 44187-44199 of the model file, verbatim): To upload an object

```json
          {
            "title": "To upload an object",
            "documentation": "The following example uploads an object to a versioning-enabled bucket. The source file is specified using Windows file syntax. S3 returns VersionId of the newly created object.",
            "input": {
              "Body": "HappyFace.jpg",
              "Bucket": "examplebucket",
              "Key": "HappyFace.jpg"
            },
            "output": {
              "VersionId": "tpf3zF08nBplQK1XLOefGskR7mGDwcDk",
              "ETag": "\"6805f2cfc46c0f04559748bb039d69ae\""
            }
          },
```

Example from the model (`smithy.api#examples` of `PutObject`, lines 44200-44213 of the model file, verbatim): To upload an object and specify canned ACL.

```json
          {
            "title": "To upload an object and specify canned ACL.",
            "documentation": "The following example uploads and object. The request specifies optional canned ACL (access control list) to all READ access to authenticated users. If the bucket is versioning enabled, S3 returns version ID in response.",
            "input": {
              "ACL": "authenticated-read",
              "Body": "filetoupload",
              "Bucket": "examplebucket",
              "Key": "exampleobject"
            },
            "output": {
              "VersionId": "Kirh.unyZwjQ69YxcQLA8z4F5j3kJJKr",
              "ETag": "\"6805f2cfc46c0f04559748bb039d69ae\""
            }
          },
```

Example from the model (`smithy.api#examples` of `PutObject`, lines 44214-44227 of the model file, verbatim): To upload an object and specify optional tags

```json
          {
            "title": "To upload an object and specify optional tags",
            "documentation": "The following example uploads an object. The request specifies optional object tags. The bucket is versioned, therefore S3 returns version ID of the newly created object.",
            "input": {
              "Body": "c:\\HappyFace.jpg",
              "Bucket": "examplebucket",
              "Key": "HappyFace.jpg",
              "Tagging": "key1=value1&key2=value2"
            },
            "output": {
              "VersionId": "psM2sYY4.o1501dSx8wMvnkOzSBB.V4a",
              "ETag": "\"6805f2cfc46c0f04559748bb039d69ae\""
            }
          },
```

Example from the model (`smithy.api#examples` of `PutObject`, lines 44228-44243 of the model file, verbatim): To upload an object and specify server-side encryption and object tags

```json
          {
            "title": "To upload an object and specify server-side encryption and object tags",
            "documentation": "The following example uploads an object. The request specifies the optional server-side encryption option. The request also specifies optional object tags. If the bucket is versioning enabled, S3 returns version ID in response.",
            "input": {
              "Body": "filetoupload",
              "Bucket": "examplebucket",
              "Key": "exampleobject",
              "ServerSideEncryption": "AES256",
              "Tagging": "key1=value1&key2=value2"
            },
            "output": {
              "VersionId": "Ri.vC6qVlA4dEnjgRV4ZHsHoFIjqEMNt",
              "ETag": "\"6805f2cfc46c0f04559748bb039d69ae\"",
              "ServerSideEncryption": "AES256"
            }
          },
```

Example from the model (`smithy.api#examples` of `PutObject`, lines 44244-44260 of the model file, verbatim): To upload object and specify user-defined metadata

```json
          {
            "title": "To upload object and specify user-defined metadata",
            "documentation": "The following example creates an object. The request also specifies optional metadata. If the bucket is versioning enabled, S3 returns version ID in response.",
            "input": {
              "Body": "filetoupload",
              "Bucket": "examplebucket",
              "Key": "exampleobject",
              "Metadata": {
                "metadata1": "value1",
                "metadata2": "value2"
              }
            },
            "output": {
              "VersionId": "pSKidl4pHBiNwukdbcPXAIs.sshFFOc0",
              "ETag": "\"6805f2cfc46c0f04559748bb039d69ae\""
            }
          }
```

### `PutObjectAcl`

- Important:<br>End of support notice: As of October 1, 2025, Amazon S3 has discontinued support for Email Grantee Access Control Lists (ACLs). If you attempt to use an Email Grantee ACL in a request after October 1, 2025, the request will receive an `HTTP 405` (Method Not Allowed) error.<br>This change affects the following Amazon Web Services Regions: US East (N. Virginia), US West (N. California), US West (Oregon), Asia Pacific (Singapore), Asia Pacific (Sydney), Asia Pacific (Tokyo), Europe (Ireland), and South America (São Paulo).<br>Note:<br>This operation is not supported for directory buckets.<br>Uses the `acl` subresource to set the access control list (ACL) permissions for a new or existing object in an S3 bucket. You must have the `WRITE_ACP` permission to set the ACL of an object. For more information, see [What permissions can I grant?](https://docs.aws.amazon.com/AmazonS3/latest/dev/acl-overview.html#permissions) in the Amazon S3 User Guide.<br>This functionality is not supported for Amazon S3 on Outposts.<br>Depending on your application needs, you can choose to set the ACL on an object using either the request body or the headers. For example, if you have an existing application that updates a bucket ACL using the request body, you can continue to use that approach. For more information, see [Access Control List (ACL) Overview](https://docs.aws.amazon.com/AmazonS3/latest/dev/acl-overview.html) in the Amazon S3 User Guide.<br>Important:<br>If your bucket uses the bucket owner enforced setting for S3 Object Ownership, ACLs are disabled and no longer affect permissions. You must use policies to grant access to your bucket and the objects in it. Requests to set ACLs or update ACLs fail and return the `AccessControlListNotSupported` error code. Requests to read ACLs are still supported. For more information, see [Controlling object ownership](https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html) in the Amazon S3 User Guide.<br>Permissions<br>You can set access permissions using one of the following methods:<br>- Specify a canned ACL with the `x-amz-acl` request header. Amazon S3 supports a set of predefined ACLs, known as canned ACLs. Each canned ACL has a predefined set of grantees and permissions. Specify the canned ACL name as the value of `x-amz-ac`l. If you use this header, you cannot use other access control-specific headers in your request. For more information, see [Canned ACL](https://docs.aws.amazon.com/AmazonS3/latest/dev/acl-overview.html#CannedACL).<br>- Specify access permissions explicitly with the `x-amz-grant-read`, `x-amz-grant-read-acp`, `x-amz-grant-write-acp`, and `x-amz-grant-full-control` headers. When using these headers, you specify explicit access permissions and grantees (Amazon Web Services accounts or Amazon S3 groups) who will receive the permission. If you use these ACL-specific headers, you cannot use `x-amz-acl` header to set a canned ACL. These parameters map to the set of permissions that Amazon S3 supports in an ACL. For more information, see [Access Control List (ACL) Overview](https://docs.aws.amazon.com/AmazonS3/latest/dev/acl-overview.html).<br>You specify each grantee as a type=value pair, where the type is one of the following:<br>- `id` – if the value specified is the canonical user ID of an Amazon Web Services account<br>- `uri` – if you are granting permissions to a predefined group<br>- `emailAddress` – if the value specified is the email address of an Amazon Web Services account<br>Note:<br>Using email addresses to specify a grantee is only supported in the following Amazon Web Services Regions:<br>- US East (N. Virginia)<br>- US West (N. California)<br>- US West (Oregon)<br>- Asia Pacific (Singapore)<br>- Asia Pacific (Sydney)<br>- Asia Pacific (Tokyo)<br>- Europe (Ireland)<br>- South America (São Paulo)<br>For a list of all the Amazon S3 supported Regions and endpoints, see [Regions and Endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html#s3_region) in the Amazon Web Services General Reference.<br>For example, the following `x-amz-grant-read` header grants list objects permission to the two Amazon Web Services accounts identified by their email addresses.<br>`x-amz-grant-read: emailAddress="xyz@amazon.com", emailAddress="abc@amazon.com"`<br>You can use either a canned ACL or specify access permissions explicitly. You cannot do both.<br>Grantee Values<br>You can specify the person (grantee) to whom you're assigning access rights (using request elements) in the following ways. For examples of how to specify these grantee values in JSON format, see the Amazon Web Services CLI example in [Enabling Amazon S3 server access logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html) in the Amazon S3 User Guide.<br>- By the person's ID:<br>`<Grantee xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:type="CanonicalUser"><ID><>ID<></ID><DisplayName><>GranteesEmail<></DisplayName> </Grantee>`<br>DisplayName is optional and ignored in the request.<br>- By URI:<br>`<Grantee xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:type="Group"><URI><>http://acs.amazonaws.com/groups/global/AuthenticatedUsers<></URI></Grantee>`<br>- By Email address:<br>`<Grantee xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:type="AmazonCustomerByEmail"><EmailAddress><>Grantees@email.com<></EmailAddress>lt;/Grantee>`<br>The grantee is resolved to the CanonicalUser and, in a response to a GET Object acl request, appears as the CanonicalUser.<br>Note:<br>Using email addresses to specify a grantee is only supported in the following Amazon Web Services Regions:<br>- US East (N. Virginia)<br>- US West (N. California)<br>- US West (Oregon)<br>- Asia Pacific (Singapore)<br>- Asia Pacific (Sydney)<br>- Asia Pacific (Tokyo)<br>- Europe (Ireland)<br>- South America (São Paulo)<br>For a list of all the Amazon S3 supported Regions and endpoints, see [Regions and Endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html#s3_region) in the Amazon Web Services General Reference.<br>Versioning<br>The ACL of an object is set at the object version level. By default, PUT sets the ACL of the current version of an object. To set the ACL of a different version, use the `versionId` subresource.<br>The following operations are related to `PutObjectAcl`:<br>- [CopyObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CopyObject.html)<br>- [GetObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html)<br>Important:<br>You must URL encode any signed header values that contain spaces. For example, if your header value is `my file.txt`, containing two spaces after `my`, you must URL encode this value to `my%20%20file.txt`.
- HTTP: `PUT /{Bucket}/{Key+}?acl` (success 200)
- CLI: `aws s3api put-object-acl`
- boto3: `put_object_acl` (client `s3`)
- IAM actions: `s3:PutObjectAcl`, `s3:PutObjectVersionAcl`, `s3-object-lambda:PutObjectAcl`, `s3-outposts:PutObjectAcl`

Request (`PutObjectAclRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ACL` | [ObjectCannedACL](shapes-2.md#objectcannedacl) | header `x-amz-acl` | no |  | The canned ACL to apply to the object. For more information, see [Canned ACL](https://docs.aws.amazon.com/AmazonS3/latest/dev/acl-overview.html#CannedACL). |
| `AccessControlPolicy` | [AccessControlPolicy](shapes-1.md#accesscontrolpolicy) | payload | no |  | Contains the elements that set the ACL permissions for an object per grantee. |
| `Bucket` | string | uri | yes |  | The bucket name that contains the object to which you want to attach the ACL.<br>Access points - When you use this action with an access point for general purpose buckets, you must provide the alias of the access point in place of the bucket name or specify the access point ARN. When you use this action with an access point for directory buckets, you must provide the access point name in place of the bucket name. When using the access point ARN, you must direct requests to the access point hostname. The access point hostname takes the form AccessPointName-AccountId.s3-accesspoint.Region.amazonaws.com. When using this action with an access point through the Amazon Web Services SDKs, you provide the access point ARN in place of the bucket name. For more information about access point ARNs, see [Using access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-access-points.html) in the Amazon S3 User Guide.<br>S3 on Outposts - When you use this action with S3 on Outposts, you must direct requests to the S3 on Outposts hostname. The S3 on Outposts hostname takes the form `AccessPointName-AccountId.outpostID.s3-outposts.Region.amazonaws.com`. When you use this action with S3 on Outposts, the destination bucket must be the Outposts access point ARN or the access point alias. For more information about S3 on Outposts, see [What is S3 on Outposts?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the Amazon S3 User Guide. |
| `ContentMD5` | string | header `Content-MD5` | no |  | The Base64 encoded 128-bit `MD5` digest of the data. This header must be used as a message integrity check to verify that the request body was not corrupted in transit. For more information, go to [RFC 1864.>](http://www.ietf.org/rfc/rfc1864.txt)<br>For requests made using the Amazon Web Services Command Line Interface (CLI) or Amazon Web Services SDKs, this field is calculated automatically. |
| `ChecksumAlgorithm` | [ChecksumAlgorithm](shapes-1.md#checksumalgorithm) | header `x-amz-sdk-checksum-algorithm` | no |  | Indicates the algorithm used to create the checksum for the object when you use the SDK. This header will not provide any additional functionality if you don't use the SDK. When you send this header, there must be a corresponding `x-amz-checksum` or `x-amz-trailer` header sent. Otherwise, Amazon S3 fails the request with the HTTP status code `400 Bad Request`. For more information, see [Checking object integrity](https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html) in the Amazon S3 User Guide.<br>If you provide an individual checksum, Amazon S3 ignores any provided `ChecksumAlgorithm` parameter. |
| `GrantFullControl` | string | header `x-amz-grant-full-control` | no |  | Allows grantee the read, write, read ACP, and write ACP permissions on the bucket.<br>This functionality is not supported for Amazon S3 on Outposts. |
| `GrantRead` | string | header `x-amz-grant-read` | no |  | Allows grantee to list the objects in the bucket.<br>This functionality is not supported for Amazon S3 on Outposts. |
| `GrantReadACP` | string | header `x-amz-grant-read-acp` | no |  | Allows grantee to read the bucket ACL.<br>This functionality is not supported for Amazon S3 on Outposts. |
| `GrantWrite` | string | header `x-amz-grant-write` | no |  | Allows grantee to create new objects in the bucket.<br>For the bucket and object owners of existing objects, also allows deletions and overwrites of those objects. |
| `GrantWriteACP` | string | header `x-amz-grant-write-acp` | no |  | Allows grantee to write the ACL for the applicable bucket.<br>This functionality is not supported for Amazon S3 on Outposts. |
| `Key` | string | uri | yes | length 1.. | Key for which the PUT action was initiated. |
| `RequestPayer` | [RequestPayer](shapes-2.md#requestpayer) | header `x-amz-request-payer` | no |  |  |
| `VersionId` | string | query `versionId` | no |  | Version ID used to reference a specific version of the object.<br>Note:<br>This functionality is not supported for directory buckets. |
| `ExpectedBucketOwner` | string | header `x-amz-expected-bucket-owner` | no |  | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

Response (`PutObjectAclOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestCharged` | [RequestCharged](shapes-2.md#requestcharged) | header `x-amz-request-charged` |  |  |

Errors: [`NoSuchKey`](shapes-2.md#nosuchkey)

Example from the model (`smithy.api#examples` of `PutObjectAcl`, lines 44289-44300 of the model file, verbatim): To grant permissions using object ACL

```json
          {
            "title": "To grant permissions using object ACL",
            "documentation": "The following example adds grants to an object ACL. The first permission grants user1 and user2 FULL_CONTROL and the AllUsers group READ permission.",
            "input": {
              "AccessControlPolicy": {},
              "Bucket": "examplebucket",
              "GrantFullControl": "emailaddress=user1@example.com,emailaddress=user2@example.com",
              "GrantRead": "uri=http://acs.amazonaws.com/groups/global/AllUsers",
              "Key": "HappyFace.jpg"
            },
            "output": {}
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/s3/service/2006-03-01/s3-2006-03-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- End of support: the model description of the operation `PutBucketAcl` says "End of support notice: As of October 1, 2025, Amazon S3 has discontinued support for Email Grantee Access Control Lists (ACLs). If you attempt to use an Email Grantee ACL in a request after October 1, 2025, the request will receive an HTTP 405 (Method Not Allowed) error.".
- End of support: the model description of the operation `PutBucketLogging` says "End of support notice: As of October 1, 2025, Amazon S3 has discontinued support for Email Grantee Access Control Lists (ACLs). If you attempt to use an Email Grantee ACL in a request after October 1, 2025, the request will receive an HTTP 405 (Method Not Allowed) error.".
- End of support: the model description of the operation `PutObject` says "End of support notice: As of October 1, 2025, Amazon S3 has discontinued support for Email Grantee Access Control Lists (ACLs). If you attempt to use an Email Grantee ACL in a request after October 1, 2025, the request will receive an HTTP 405 (Method Not Allowed) error.".
- End of support: the model description of the operation `PutObjectAcl` says "End of support notice: As of October 1, 2025, Amazon S3 has discontinued support for Email Grantee Access Control Lists (ACLs). If you attempt to use an Email Grantee ACL in a request after October 1, 2025, the request will receive an HTTP 405 (Method Not Allowed) error.".
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3-object-lambda.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3outposts.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3express.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `ListObjectAnnotations`: `s3:ListObjectAnnotations` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectAnnotations.html) | `PutBucketAbac`: `s3:PutBucketAbac` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketAbac.html) | `PutBucketDefaultStorageClass`: `s3:PutBucketDefaultStorageClass` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketDefaultStorageClass.html) | `PutBucketPolicy`: `s3express:PutBucketPolicy` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketPolicy.html) | `PutBucketVersioning`: `s3-outposts:PutBucketVersioning` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketVersioning.html) | `PutObject`: `s3-outposts:PutObject` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html) | `PutObjectAcl`: `s3-outposts:PutObjectAcl` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectAcl.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/s3/2006-03-01/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/s3api/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
