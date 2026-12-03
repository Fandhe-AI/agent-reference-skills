---
source: https://docs.aws.amazon.com/cli/latest/reference/s3api/wait/index.html
---

# aws s3api wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### bucket-exists

Wait until 200 response is received when polling with `head-bucket`. It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 20 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/s3-2006-03-01/HeadBucket)

#### Synopsis

```
  bucket-exists
--bucket <value>
[--expected-bucket-owner <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Examples

**To wait (pause running) until a bucket exists**

The following `wait bucket-exists` example pauses and continues only after it can confirm that the specified bucket exists.

```bash
aws s3api wait bucket-exists \
    --bucket amzn-s3-demo-bucket
```

This command produces no output.

For more information, see [General purpose buckets overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingBucket.html) in the *Amazon S3 User Guide*.

#### Output

None

### bucket-not-exists

Wait until 404 response is received when polling with `head-bucket`. It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 20 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/s3-2006-03-01/HeadBucket)

#### Synopsis

```
  bucket-not-exists
--bucket <value>
[--expected-bucket-owner <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Examples

**To wait (pause running) until a bucket no longer exists**

The following `wait bucket-not-exists` example pauses and continues only after it can confirm that the specified bucket doesn’t exist.

```bash
aws s3api wait bucket-not-exists \
    --bucket amzn-s3-demo-bucket
```

This command produces no output.

For more information, see [Deleting a general purpose bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-bucket.html) in the *Amazon S3 User Guide*.

#### Output

None

### object-exists

Wait until 200 response is received when polling with `head-object`. It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 20 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/s3-2006-03-01/HeadObject)

#### Synopsis

```
  object-exists
--bucket <value>
[--if-match <value>]
[--if-modified-since <value>]
[--if-none-match <value>]
[--if-unmodified-since <value>]
--key <value>
[--range <value>]
[--response-cache-control <value>]
[--response-content-disposition <value>]
[--response-content-encoding <value>]
[--response-content-language <value>]
[--response-content-type <value>]
[--response-expires <value>]
[--version-id <value>]
[--sse-customer-algorithm <value>]
[--sse-customer-key <value>]
[--sse-customer-key-md5 <value>]
[--request-payer <value>]
[--part-number <value>]
[--expected-bucket-owner <value>]
[--checksum-mode <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Examples

**To wait (pause running) until an object exists**

The following `wait object-exists` example pauses and continues only after it can confirm that the specified object (`--key`) in the specified bucket exists.

```bash
aws s3api wait object-exists \
    --bucket amzn-s3-demo-bucket \
    --key doc1.rtf
```

This command produces no output.

For more information, see [Amazon S3 objects overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingObjects.html) in the *Amazon S3 User Guide*.

#### Output

None

### object-not-exists

Wait until 404 response is received when polling with `head-object`. It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 20 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/s3-2006-03-01/HeadObject)

#### Synopsis

```
  object-not-exists
--bucket <value>
[--if-match <value>]
[--if-modified-since <value>]
[--if-none-match <value>]
[--if-unmodified-since <value>]
--key <value>
[--range <value>]
[--response-cache-control <value>]
[--response-content-disposition <value>]
[--response-content-encoding <value>]
[--response-content-language <value>]
[--response-content-type <value>]
[--response-expires <value>]
[--version-id <value>]
[--sse-customer-algorithm <value>]
[--sse-customer-key <value>]
[--sse-customer-key-md5 <value>]
[--request-payer <value>]
[--part-number <value>]
[--expected-bucket-owner <value>]
[--checksum-mode <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Examples

**To wait (pause running) until an object no longer exists**

The following `wait object-not-exists` example pauses and continues only after it can confirm that the specified object (`--key`) in the specified bucket doesn’t exist.

```bash
aws s3api wait object-not-exists \
    --bucket amzn-s3-demo-bucket \
    --key doc1.rtf
```

This command produces no output.

For more information, see [Deleting Amazon S3 objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeletingObjects.html) in the *Amazon S3 User Guide*.

#### Output

None

## Options / Props

### bucket-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--bucket` | string | yes | The bucket name.<br>**Directory buckets** - When you use this operation with a directory bucket, you must use virtual-hosted-style requests in the format `<Bucket-name>.s3express-<zone-id>.<region-code>.amazonaws.com` . Path-style requests are not supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must follow the format `<bucket-base-name>--<zone-id>--x-s3` (for example, `amzn-s3-demo-bucket--usw2-az1--x-s3` ). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the *Amazon S3 User Guide* .<br>**Access points** - When you use this action with an access point for general purpose buckets, you must provide the alias of the access point in place of the bucket name or specify the access point ARN. When you use this action with an access point for directory buckets, you must provide the access point name in place of the bucket name. When using the access point ARN, you must direct requests to the access point hostname. The access point hostname takes the form *AccessPointName* -*AccountId* .s3-accesspoint.\*Region\* .amazonaws.com. When using this action with an access point through the Amazon Web Services SDKs, you provide the access point ARN in place of the bucket name. For more information about access point ARNs, see [Using access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-access-points.html) in the *Amazon S3 User Guide* .<br>**Object Lambda access points** - When you use this API operation with an Object Lambda access point, provide the alias of the Object Lambda access point in place of the bucket name. If the Object Lambda access point alias in a request is not valid, the error code `InvalidAccessPointAliasError` is returned. For more information about `InvalidAccessPointAliasError` , see [List of Error Codes](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#ErrorCodeList) .<br>NOTE<br>Object Lambda access points are not supported by directory buckets.<br>**S3 on Outposts** - When you use this action with S3 on Outposts, you must direct requests to the S3 on Outposts hostname. The S3 on Outposts hostname takes the form `<AccessPointName>-<AccountId>.<outpostID>.s3-outposts.<Region>.amazonaws.com` . When you use this action with S3 on Outposts, the destination bucket must be the Outposts access point ARN or the access point alias. For more information about S3 on Outposts, see [What is S3 on Outposts?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the *Amazon S3 User Guide* . |
| `--expected-bucket-owner` | string | no | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

### bucket-not-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--bucket` | string | yes | The bucket name.<br>**Directory buckets** - When you use this operation with a directory bucket, you must use virtual-hosted-style requests in the format `<Bucket-name>.s3express-<zone-id>.<region-code>.amazonaws.com` . Path-style requests are not supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must follow the format `<bucket-base-name>--<zone-id>--x-s3` (for example, `amzn-s3-demo-bucket--usw2-az1--x-s3` ). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the *Amazon S3 User Guide* .<br>**Access points** - When you use this action with an access point for general purpose buckets, you must provide the alias of the access point in place of the bucket name or specify the access point ARN. When you use this action with an access point for directory buckets, you must provide the access point name in place of the bucket name. When using the access point ARN, you must direct requests to the access point hostname. The access point hostname takes the form *AccessPointName* -*AccountId* .s3-accesspoint.\*Region\* .amazonaws.com. When using this action with an access point through the Amazon Web Services SDKs, you provide the access point ARN in place of the bucket name. For more information about access point ARNs, see [Using access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-access-points.html) in the *Amazon S3 User Guide* .<br>**Object Lambda access points** - When you use this API operation with an Object Lambda access point, provide the alias of the Object Lambda access point in place of the bucket name. If the Object Lambda access point alias in a request is not valid, the error code `InvalidAccessPointAliasError` is returned. For more information about `InvalidAccessPointAliasError` , see [List of Error Codes](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#ErrorCodeList) .<br>NOTE<br>Object Lambda access points are not supported by directory buckets.<br>**S3 on Outposts** - When you use this action with S3 on Outposts, you must direct requests to the S3 on Outposts hostname. The S3 on Outposts hostname takes the form `<AccessPointName>-<AccountId>.<outpostID>.s3-outposts.<Region>.amazonaws.com` . When you use this action with S3 on Outposts, the destination bucket must be the Outposts access point ARN or the access point alias. For more information about S3 on Outposts, see [What is S3 on Outposts?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the *Amazon S3 User Guide* . |
| `--expected-bucket-owner` | string | no | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |

### object-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--bucket` | string | yes | The name of the bucket that contains the object.<br>**Directory buckets** - When you use this operation with a directory bucket, you must use virtual-hosted-style requests in the format `<Bucket-name>.s3express-<zone-id>.<region-code>.amazonaws.com` . Path-style requests are not supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must follow the format `<bucket-base-name>--<zone-id>--x-s3` (for example, `amzn-s3-demo-bucket--usw2-az1--x-s3` ). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the *Amazon S3 User Guide* .<br>**Access points** - When you use this action with an access point for general purpose buckets, you must provide the alias of the access point in place of the bucket name or specify the access point ARN. When you use this action with an access point for directory buckets, you must provide the access point name in place of the bucket name. When using the access point ARN, you must direct requests to the access point hostname. The access point hostname takes the form *AccessPointName* -*AccountId* .s3-accesspoint.\*Region\* .amazonaws.com. When using this action with an access point through the Amazon Web Services SDKs, you provide the access point ARN in place of the bucket name. For more information about access point ARNs, see [Using access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-access-points.html) in the *Amazon S3 User Guide* .<br>NOTE<br>Object Lambda access points are not supported by directory buckets.<br>**S3 on Outposts** - When you use this action with S3 on Outposts, you must direct requests to the S3 on Outposts hostname. The S3 on Outposts hostname takes the form `<AccessPointName>-<AccountId>.<outpostID>.s3-outposts.<Region>.amazonaws.com` . When you use this action with S3 on Outposts, the destination bucket must be the Outposts access point ARN or the access point alias. For more information about S3 on Outposts, see [What is S3 on Outposts?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the *Amazon S3 User Guide* . |
| `--if-match` | string | no | Return the object only if its entity tag (ETag) is the same as the one specified; otherwise, return a 412 (precondition failed) error.<br>If both of the `If-Match` and `If-Unmodified-Since` headers are present in the request as follows:<br>- `If-Match` condition evaluates to `true` , and;<br>- `If-Unmodified-Since` condition evaluates to `false` ;<br>Then Amazon S3 returns `200 OK` and the data requested.<br>For more information about conditional requests, see [RFC 7232](https://tools.ietf.org/html/rfc7232) . |
| `--if-modified-since` | timestamp | no | Return the object only if it has been modified since the specified time; otherwise, return a 304 (not modified) error.<br>If both of the `If-None-Match` and `If-Modified-Since` headers are present in the request as follows:<br>- `If-None-Match` condition evaluates to `false` , and;<br>- `If-Modified-Since` condition evaluates to `true` ;<br>Then Amazon S3 returns the `304 Not Modified` response code.<br>For more information about conditional requests, see [RFC 7232](https://tools.ietf.org/html/rfc7232) . |
| `--if-none-match` | string | no | Return the object only if its entity tag (ETag) is different from the one specified; otherwise, return a 304 (not modified) error.<br>If both of the `If-None-Match` and `If-Modified-Since` headers are present in the request as follows:<br>- `If-None-Match` condition evaluates to `false` , and;<br>- `If-Modified-Since` condition evaluates to `true` ;<br>Then Amazon S3 returns the `304 Not Modified` response code.<br>For more information about conditional requests, see [RFC 7232](https://tools.ietf.org/html/rfc7232) . |
| `--if-unmodified-since` | timestamp | no | Return the object only if it has not been modified since the specified time; otherwise, return a 412 (precondition failed) error.<br>If both of the `If-Match` and `If-Unmodified-Since` headers are present in the request as follows:<br>- `If-Match` condition evaluates to `true` , and;<br>- `If-Unmodified-Since` condition evaluates to `false` ;<br>Then Amazon S3 returns `200 OK` and the data requested.<br>For more information about conditional requests, see [RFC 7232](https://tools.ietf.org/html/rfc7232) . |
| `--key` | string | yes | The object key.<br>Constraints:<br>- min: `1` |
| `--range` | string | no | HeadObject returns only the metadata for an object. If the Range is satisfiable, only the `ContentLength` is affected in the response. If the Range is not satisfiable, S3 returns a `416 - Requested Range Not Satisfiable` error. |
| `--response-cache-control` | string | no | Sets the `Cache-Control` header of the response. |
| `--response-content-disposition` | string | no | Sets the `Content-Disposition` header of the response. |
| `--response-content-encoding` | string | no | Sets the `Content-Encoding` header of the response. |
| `--response-content-language` | string | no | Sets the `Content-Language` header of the response. |
| `--response-content-type` | string | no | Sets the `Content-Type` header of the response. |
| `--response-expires` | timestamp | no | Sets the `Expires` header of the response. |
| `--version-id` | string | no | Version ID used to reference a specific version of the object.<br>NOTE<br>For directory buckets in this API operation, only the `null` value of the version ID is supported. |
| `--sse-customer-algorithm` | string | no | Specifies the algorithm to use when encrypting the object (for example, AES256).<br>NOTE<br>This functionality is not supported for directory buckets. |
| `--sse-customer-key` | string | no | Specifies the customer-provided encryption key for Amazon S3 to use in encrypting data. This value is used to store the object and then it is discarded; Amazon S3 does not store the encryption key. The key must be appropriate for use with the algorithm specified in the `x-amz-server-side-encryption-customer-algorithm` header.<br>NOTE<br>This functionality is not supported for directory buckets. |
| `--sse-customer-key-md5` | string | no | Specifies the 128-bit MD5 digest of the encryption key according to RFC 1321. Amazon S3 uses this header for a message integrity check to ensure that the encryption key was transmitted without error.<br>NOTE<br>This functionality is not supported for directory buckets. |
| `--request-payer` | string | no | Confirms that the requester knows that they will be charged for the request. Bucket owners need not specify this parameter in their requests. If either the source or destination S3 bucket has Requester Pays enabled, the requester will pay for the corresponding charges. For information about downloading objects from Requester Pays buckets, see [Downloading Objects in Requester Pays Buckets](https://docs.aws.amazon.com/AmazonS3/latest/dev/ObjectsinRequesterPaysBuckets.html) in the *Amazon S3 User Guide* .<br>NOTE<br>This functionality is not supported for directory buckets.<br>Possible values:<br>- `requester` |
| `--part-number` | integer | no | Part number of the object being read. This is a positive integer between 1 and 10,000. Effectively performs a ‘ranged’ HEAD request for the part specified. Useful querying about the size of the part and the number of parts in this object. |
| `--expected-bucket-owner` | string | no | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |
| `--checksum-mode` | string | no | To retrieve the checksum, this parameter must be enabled.<br>**General purpose buckets** - If you enable checksum mode and the object is uploaded with a [checksum](https://docs.aws.amazon.com/AmazonS3/latest/API/API_Checksum.html) and encrypted with an Key Management Service (KMS) key, you must have permission to use the `kms:Decrypt` action to retrieve the checksum.<br>**Directory buckets** - If you enable `ChecksumMode` and the object is encrypted with Amazon Web Services Key Management Service (Amazon Web Services KMS), you must also have the `kms:GenerateDataKey` and `kms:Decrypt` permissions in IAM identity-based policies and KMS key policies for the KMS key to retrieve the checksum of the object.<br>Possible values:<br>- `ENABLED` |

### object-not-exists

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--bucket` | string | yes | The name of the bucket that contains the object.<br>**Directory buckets** - When you use this operation with a directory bucket, you must use virtual-hosted-style requests in the format `<Bucket-name>.s3express-<zone-id>.<region-code>.amazonaws.com` . Path-style requests are not supported. Directory bucket names must be unique in the chosen Zone (Availability Zone or Local Zone). Bucket names must follow the format `<bucket-base-name>--<zone-id>--x-s3` (for example, `amzn-s3-demo-bucket--usw2-az1--x-s3` ). For information about bucket naming restrictions, see [Directory bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-naming-rules.html) in the *Amazon S3 User Guide* .<br>**Access points** - When you use this action with an access point for general purpose buckets, you must provide the alias of the access point in place of the bucket name or specify the access point ARN. When you use this action with an access point for directory buckets, you must provide the access point name in place of the bucket name. When using the access point ARN, you must direct requests to the access point hostname. The access point hostname takes the form *AccessPointName* -*AccountId* .s3-accesspoint.\*Region\* .amazonaws.com. When using this action with an access point through the Amazon Web Services SDKs, you provide the access point ARN in place of the bucket name. For more information about access point ARNs, see [Using access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-access-points.html) in the *Amazon S3 User Guide* .<br>NOTE<br>Object Lambda access points are not supported by directory buckets.<br>**S3 on Outposts** - When you use this action with S3 on Outposts, you must direct requests to the S3 on Outposts hostname. The S3 on Outposts hostname takes the form `<AccessPointName>-<AccountId>.<outpostID>.s3-outposts.<Region>.amazonaws.com` . When you use this action with S3 on Outposts, the destination bucket must be the Outposts access point ARN or the access point alias. For more information about S3 on Outposts, see [What is S3 on Outposts?](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the *Amazon S3 User Guide* . |
| `--if-match` | string | no | Return the object only if its entity tag (ETag) is the same as the one specified; otherwise, return a 412 (precondition failed) error.<br>If both of the `If-Match` and `If-Unmodified-Since` headers are present in the request as follows:<br>- `If-Match` condition evaluates to `true` , and;<br>- `If-Unmodified-Since` condition evaluates to `false` ;<br>Then Amazon S3 returns `200 OK` and the data requested.<br>For more information about conditional requests, see [RFC 7232](https://tools.ietf.org/html/rfc7232) . |
| `--if-modified-since` | timestamp | no | Return the object only if it has been modified since the specified time; otherwise, return a 304 (not modified) error.<br>If both of the `If-None-Match` and `If-Modified-Since` headers are present in the request as follows:<br>- `If-None-Match` condition evaluates to `false` , and;<br>- `If-Modified-Since` condition evaluates to `true` ;<br>Then Amazon S3 returns the `304 Not Modified` response code.<br>For more information about conditional requests, see [RFC 7232](https://tools.ietf.org/html/rfc7232) . |
| `--if-none-match` | string | no | Return the object only if its entity tag (ETag) is different from the one specified; otherwise, return a 304 (not modified) error.<br>If both of the `If-None-Match` and `If-Modified-Since` headers are present in the request as follows:<br>- `If-None-Match` condition evaluates to `false` , and;<br>- `If-Modified-Since` condition evaluates to `true` ;<br>Then Amazon S3 returns the `304 Not Modified` response code.<br>For more information about conditional requests, see [RFC 7232](https://tools.ietf.org/html/rfc7232) . |
| `--if-unmodified-since` | timestamp | no | Return the object only if it has not been modified since the specified time; otherwise, return a 412 (precondition failed) error.<br>If both of the `If-Match` and `If-Unmodified-Since` headers are present in the request as follows:<br>- `If-Match` condition evaluates to `true` , and;<br>- `If-Unmodified-Since` condition evaluates to `false` ;<br>Then Amazon S3 returns `200 OK` and the data requested.<br>For more information about conditional requests, see [RFC 7232](https://tools.ietf.org/html/rfc7232) . |
| `--key` | string | yes | The object key.<br>Constraints:<br>- min: `1` |
| `--range` | string | no | HeadObject returns only the metadata for an object. If the Range is satisfiable, only the `ContentLength` is affected in the response. If the Range is not satisfiable, S3 returns a `416 - Requested Range Not Satisfiable` error. |
| `--response-cache-control` | string | no | Sets the `Cache-Control` header of the response. |
| `--response-content-disposition` | string | no | Sets the `Content-Disposition` header of the response. |
| `--response-content-encoding` | string | no | Sets the `Content-Encoding` header of the response. |
| `--response-content-language` | string | no | Sets the `Content-Language` header of the response. |
| `--response-content-type` | string | no | Sets the `Content-Type` header of the response. |
| `--response-expires` | timestamp | no | Sets the `Expires` header of the response. |
| `--version-id` | string | no | Version ID used to reference a specific version of the object.<br>NOTE<br>For directory buckets in this API operation, only the `null` value of the version ID is supported. |
| `--sse-customer-algorithm` | string | no | Specifies the algorithm to use when encrypting the object (for example, AES256).<br>NOTE<br>This functionality is not supported for directory buckets. |
| `--sse-customer-key` | string | no | Specifies the customer-provided encryption key for Amazon S3 to use in encrypting data. This value is used to store the object and then it is discarded; Amazon S3 does not store the encryption key. The key must be appropriate for use with the algorithm specified in the `x-amz-server-side-encryption-customer-algorithm` header.<br>NOTE<br>This functionality is not supported for directory buckets. |
| `--sse-customer-key-md5` | string | no | Specifies the 128-bit MD5 digest of the encryption key according to RFC 1321. Amazon S3 uses this header for a message integrity check to ensure that the encryption key was transmitted without error.<br>NOTE<br>This functionality is not supported for directory buckets. |
| `--request-payer` | string | no | Confirms that the requester knows that they will be charged for the request. Bucket owners need not specify this parameter in their requests. If either the source or destination S3 bucket has Requester Pays enabled, the requester will pay for the corresponding charges. For information about downloading objects from Requester Pays buckets, see [Downloading Objects in Requester Pays Buckets](https://docs.aws.amazon.com/AmazonS3/latest/dev/ObjectsinRequesterPaysBuckets.html) in the *Amazon S3 User Guide* .<br>NOTE<br>This functionality is not supported for directory buckets.<br>Possible values:<br>- `requester` |
| `--part-number` | integer | no | Part number of the object being read. This is a positive integer between 1 and 10,000. Effectively performs a ‘ranged’ HEAD request for the part specified. Useful querying about the size of the part and the number of parts in this object. |
| `--expected-bucket-owner` | string | no | The account ID of the expected bucket owner. If the account ID that you provide does not match the actual owner of the bucket, the request fails with the HTTP status code `403 Forbidden` (access denied). |
| `--checksum-mode` | string | no | To retrieve the checksum, this parameter must be enabled.<br>**General purpose buckets** - If you enable checksum mode and the object is uploaded with a [checksum](https://docs.aws.amazon.com/AmazonS3/latest/API/API_Checksum.html) and encrypted with an Key Management Service (KMS) key, you must have permission to use the `kms:Decrypt` action to retrieve the checksum.<br>**Directory buckets** - If you enable `ChecksumMode` and the object is encrypted with Amazon Web Services Key Management Service (Amazon Web Services KMS), you must also have the `kms:GenerateDataKey` and `kms:Decrypt` permissions in IAM identity-based policies and KMS key policies for the KMS key to retrieve the checksum of the object.<br>Possible values:<br>- `ENABLED` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/s3api/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/s3api/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/s3api/wait/bucket-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/s3api/wait/bucket-exists.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/s3api/wait/bucket-not-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/s3api/wait/bucket-not-exists.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/s3api/wait/object-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/s3api/wait/object-exists.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/s3api/wait/object-not-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/s3api/wait/object-not-exists.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/s3/2006-03-01/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.
- Corrected from the official docs: 16 reStructuredText inline literal(s) that the Markdown twin renders as escaped double backticks with stray spaces are written as inline code without the spaces, with the emphasized placeholders as `<name>` (a literal that follows "for example," is a concrete value and keeps its text without the emphasis). In 8 of them the en dash (–) of the directory bucket name format is written as `--`, as in the Amazon S3 directory bucket naming rules (`bucket-base-name--zone-id--x-s3`).

## Related

- [cli-waiters](./README.md)
