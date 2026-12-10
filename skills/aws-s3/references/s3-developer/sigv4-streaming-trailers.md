---
source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-streaming-trailers.html
---

# Signature calculations for trailing headers (chunked uploads) (AWS Signature Version 4)

## Signature / Usage

When authenticating requests using the `Authorization` header, you can also upload the payload in chunks. When you send the data for the object in chunks, you also have the option of including trailing headers. (For more information, see [Signature Calculations for the Authorization Header: Transferring Payload in Multiple Chunks (Chunked Upload) (AWS Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-streaming.html).) This section describes the steps you need to take when you want to include a trailing header at the end of your multiple chunk upload.

> [!IMPORTANT]
> When you are including trailing headers, you must send the following in your initial header:
> You must set `x-amz-content-sha256` to an appropriate value that indicates a trailer will be included. To see the acceptable values for `x-amz-content-sha256`, see [Authenticating Requests: Using the Authorization Header (AWS Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-auth-using-authorization-header.html).
> You must set `x-amz-trailer` to indicate the contents your are including in your trailing header.

 Trailing headers are only sent after the chunks have been uploaded. Previous chunks are sent as normal and signed as described in the previous sections, including sending the final chunk with a payload of 0 bytes. The trailing headers are included as their own chunk and sent after the final chunk with a payload of 0 bytes. For example, if your data ended with a 100 KB chunk, you would send the following: 
- Previous data chunks
- 100 KB final chunk of the object
- 0 bytes chunk signifying the end of the object
- Trailing headers chunk

### Examples: Checking signature calculations

You can use the examples in this section as a reference to check signature calculations in your code. Before you review the examples, note the following:

- The signature calculations in these examples use the following example security credentials.

<table>
<thead>
  <tr><th>Parameter</th><th>Value</th></tr>
</thead>
<tbody>
  <tr><td><code>AWSAccessKeyId</code></td><td><code>AKIAIOSFODNN7EXAMPLE</code></td></tr>
  <tr><td><code>AWSSecretAccessKey</code></td><td><code>wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY</code></td></tr>
</tbody>
</table>

- All examples use the request timestamp 20130524T000000Z (`Fri, 24 May 2013 00:00:00 GMT`).
- All examples use `examplebucket` as the bucket name.
- The bucket is assumed to be in the US East (N. Virginia) Region, and the credential `Scope` and the `Signing Key` calculations use `us-east-1` as the Region specifier.  For more information, see [Regions and endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html#s3_region) in the *Amazon Web Services General Reference*. 
- You can use either path style or virtual-hosted style requests. The following examples use virtual-hosted style requests, for example: 

  Adapted (not in the official docs): the language tag was changed from java to text; the block is not Java code and its content is otherwise unchanged.

  ```text
  https://examplebucket.s3.amazonaws.com/photos/photo1.jpg
  ```

  For more information, see [Virtual Hosting of Buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/VirtualHosting.html) in the *Amazon Simple Storage Service User Guide*.

The following example sends a `PUT` request to upload an object. The signature calculations assume the following:

- You are uploading a 65 KB text file, and the file content is a one-character string made up of the letter 'a'. 
- The chunk size is 64 KB. As a result, the payload is uploaded in three chunks, 64 KB, 1 KB, and the final chunk with 0 bytes of chunk data. 
- The resulting object has the key name `chunkObject.txt`.
- You are requesting `REDUCED_REDUNDANCY` as the storage class by adding the `x-amz-storage-class` request header.
- The transfer is including a CRC32C checksum value as a trailing header.

For information about the API action, see [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html). The general request syntax is as follows: 

```http
PUT /examplebucket/chunkObject.txt HTTP/1.1
Host: s3.amazonaws.com
x-amz-date: 20130524T000000Z 
x-amz-storage-class: REDUCED_REDUNDANCY
Authorization: {{SignatureToBeCalculated}}
x-amz-content-sha256: STREAMING-AWS4-HMAC-SHA256-PAYLOAD-TRAILER
Content-Encoding: aws-chunked
x-amz-decoded-content-length: 66560
x-amz-trailer: x-amz-checksum-crc32c
Content-Length: 66946
{{<Payload>}}
```

The following steps show signature calculations.

**Seed signature — Create String to Sign**

**CanonicalRequest**

Adapted (not in the official docs): the language tag was changed from java to text; the block is not Java code and its content is otherwise unchanged. Blank lines that held only spaces were emptied so that the canonical request can reproduce the published hash; the block is otherwise unchanged.

```text
PUT
/examplebucket/chunkObject.txt

content-encoding:aws-chunked
host:s3.amazonaws.com
x-amz-content-sha256:STREAMING-AWS4-HMAC-SHA256-PAYLOAD-TRAILER
x-amz-date:20130524T000000Z
x-amz-decoded-content-length:66560
x-amz-storage-class:REDUCED_REDUNDANCY
x-amz-trailer:x-amz-checksum-crc32c

content-encoding;host;x-amz-content-sha256;x-amz-date;x-amz-decoded-content-length;x-amz-storage-class;x-amz-trailer
STREAMING-AWS4-HMAC-SHA256-PAYLOAD-TRAILER
```

In the canonical request, the third line is empty because there are no query parameters in the request. The last line is the constant string provided as the value of the hashed Payload, which should be same as the value of `x-amz-content-sha256 header`.

**StringToSign**

```
AWS4-HMAC-SHA256
20130524T000000Z
20130524/us-east-1/s3/aws4_request
44d48b8c2f70eae815a0198cc73d7a546a73a93359c070abbaa5e6c7de112559
```

> [!NOTE]
> For information about each of line in the string to sign, see the diagram that explains seed signature calculation.

**SigningKey**

```xml
signing key = HMAC-SHA256(HMAC-SHA256(HMAC-SHA256(HMAC-SHA256("AWS4" + "{{<YourSecretAccessKey>}}","20130524"),"us-east-1"),"s3"),"aws4_request")						
```

**Seed Signature**

```
106e2a8a18243abcf37539882f36619c00e2dfc72633413f02d3b74544bfeb8e
```

**Authorization header**

The resulting Authorization header is as follows:

Adapted (not in the official docs): `SignedHeaders` was changed to match the `CanonicalRequest` above (`content-length` removed, `x-amz-trailer` added); the seed signature is unchanged because it is computed from that canonical request (the SHA-256 of the canonical request equals the StringToSign hash `44d48b8c...`).

```
AWS4-HMAC-SHA256 Credential=AKIAIOSFODNN7EXAMPLE/20130524/us-east-1/s3/aws4_request,SignedHeaders=content-encoding;host;x-amz-content-sha256;x-amz-date;x-amz-decoded-content-length;x-amz-storage-class;x-amz-trailer,Signature=106e2a8a18243abcf37539882f36619c00e2dfc72633413f02d3b74544bfeb8e
```

**Chunk 1: (65536 bytes, with value 97 for letter 'a')**

1. Chunk string to sign:

   ```
   AWS4-HMAC-SHA256-PAYLOAD
   20130524T000000Z
   20130524/us-east-1/s3/aws4_request
   106e2a8a18243abcf37539882f36619c00e2dfc72633413f02d3b74544bfeb8e
   e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
   bf718b6f653bebc184e1479f1935b8da974d701b893afcf49e701f3e2f9f9c5a
   ```

> [!NOTE]
> For information about each line in the string to sign, see the diagram in the preceding topic ([Calculating the Seed Signature](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-streaming.html#sigv4-chunked-upload-sig-calculation-chunk0)) that shows various components of the string to sign. For example, the last three lines consist of the following:
> {{previous-signature}}
> `hash("")`
> `hash({{current-chunk-data}})`

   1. Chunk signature:

      ```
      b474d8862b1487a5145d686f57f013e54db672cee1c953b3010fb58501ef5aa2
      ```

   1. Chunk data sent:

      ```
      10000;chunk-signature=b474d8862b1487a5145d686f57f013e54db672cee1c953b3010fb58501ef5aa2
      <65536-bytes>
      ```

**Chunk 2: (1024 bytes, with value 97 for letter 'a')**

1. Chunk string to sign:

   ```
   AWS4-HMAC-SHA256-PAYLOAD
   20130524T000000Z
   20130524/us-east-1/s3/aws4_request
   b474d8862b1487a5145d686f57f013e54db672cee1c953b3010fb58501ef5aa2
   e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
   2edc986847e209b4016e141a6dc8716d3207350f416969382d431539bf292e4a
   ```

1. Chunk signature:

   ```
   1c1344b170168f8e65b41376b44b20fe354e373826ccbbe2c1d40a8cae51e5c7
   ```

1. Chunk data sent:

   ```
   400;chunk-signature=1c1344b170168f8e65b41376b44b20fe354e373826ccbbe2c1d40a8cae51e5c7
   <1024-bytes>
   ```

**Chunk 3: (0 byte data)**

1. Chunk string to sign:

   ```
   AWS4-HMAC-SHA256-PAYLOAD
   20130524T000000Z
   20130524/us-east-1/s3/aws4_request
   1c1344b170168f8e65b41376b44b20fe354e373826ccbbe2c1d40a8cae51e5c7
   e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
   e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
   ```

1. Chunk signature:

   ```
   2ca2aba2005185cf7159c6277faf83795951dd77a3a99e6e65d5c9f85863f992
   ```

1. Chunk data sent:

   ```
   0;chunk-signature=2ca2aba2005185cf7159c6277faf83795951dd77a3a99e6e65d5c9f85863f992
   ```

**Chunk 4: Trailing headers**

1. Trailer chunk string to sign:

   ```
   AWS4-HMAC-SHA256-TRAILER
   20130524T000000Z
   20130524/us-east-1/s3/aws4_request
   2ca2aba2005185cf7159c6277faf83795951dd77a3a99e6e65d5c9f85863f992
   1e376db7e1a34a8ef1c4bcee131a2d60a1cb62503747488624e10995f448d774
   ```

> [!NOTE]
> The last two lines are `previous-signature` (the 0 byte data chunk signature), `hash`({{trailing-checksum-header-name}}:{{base64-encoded-trailing-checksum-value}}\\n).
> The hash is calculated as follows with no whitespace:
> The trailing checksum header name
> A colon (`:`)
> The base64-encoded trailing checksum value
> A newline character (`\n`).
> In this example, where you are using the `crc32c` hash algorithm, with the base64-encoded checksum value `sOO8/Q==`, you can represent the computation as follows: `hash('x-amz-checksum-crc32c:sOO8/Q==\n')`.

   1. Chunk signature:

      ```
      d81f82fc3505edab99d459891051a732e8730629a2e4a59689829ca17fe2e435
      ```

   1. Chunk data sent:

      ```
      x-amz-checksum-crc32c:sOO8/Q==
      x-amz-trailer-signature:d81f82fc3505edab99d459891051a732e8730629a2e4a59689829ca17fe2e435
      ```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-streaming-trailers.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-streaming-trailers.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15)
- Dropped languages: none of the source's Java code remains to drop; the source tags 2 non-Java blocks with `java` (see the Adapted lines) (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Adapted (not in the official docs): where the source indents a paragraph or code block after a bold-only line so that it renders as an indented code block, the indentation was removed, and list markers with no text (`1.`) left by the Markdown twin were removed (content unchanged).
- Adapted (not in the official docs): the 2 code blocks tagged `java` in the source are HTTP requests, canonical requests, URLs or header lists, not Java code; only the language tag was changed (2 to `text`) and the block contents are unchanged.
- Corrected from the official docs: the source's example `Authorization` header listed `content-length` and omitted `x-amz-trailer` in `SignedHeaders`, which disagrees with its own `CanonicalRequest`; the signed header list now matches the canonical request.
- The access key ID, secret access key and signatures in the examples are the AWS documentation placeholders (`AKIAIOSFODNN7EXAMPLE`, `wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY`) and example values, not real credentials.
- Adapted (not in the official docs): blank lines inside code blocks that held only 6 spaces in the source were emptied so that the quoted canonical requests can reproduce the published hashes (content otherwise unchanged).

## Related

- [s3-developer](./README.md)
- [Authenticating Requests: Using the Authorization Header (AWS Signature Version 4)](./sigv4-auth-using-authorization-header.md)
- [Signature Calculations for the Authorization Header: Transferring Payload in a Single Chunk (AWS Signature Version 4)](./sig-v4-header-based-auth.md)
- [Signature Calculations for the Authorization Header: Transferring Payload in Multiple Chunks (Chunked Upload) (AWS Signature Version 4)](./sigv4-streaming.md)
