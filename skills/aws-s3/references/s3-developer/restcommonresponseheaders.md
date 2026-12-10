---
source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTCommonResponseHeaders.html
---

# Common response headers

## Signature / Usage

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/get-request-ids.html

```
x-amz-request-id: 79104EXAMPLEB723 
x-amz-id-2: IOWQ4fDEXAMPLEQM+ey7N9WgVhSnQ6JEXAMPLEZb7hSQDASK+Jd1vEXAMPLEa3Km
```

## Options / Props

### Common response headers

The following table describes response headers that are common to most Amazon S3 responses.

|  Name  |  Description  | 
| --- | --- | 
| Access-Control-Allow-Credentials | A Boolean that determines if the server allows CORS requests to contain credentials. If the `Access-Control-Allow-Origin` request header is set to `'*'` then the `Access-Control-Allow-Credentials` response header will be omitted, else it is set to `true` when CORS evaluation is successful. <br />Type: Boolean<br />Default: None | 
| Access-Control-Allow-Headers  | A list of HTTP headers allowed for your CORS requests. The `Access-Control-Allow-Headers` response header is returned for successful CORS evaluations and explicitly specifies all allowed `Access-Control-Request-Headers`. <br />Type: String<br />Default: None | 
| Access-Control-Allow-Methods | A list that specifies which HTTP methods are allowed. Amazon S3 will only allow CORS requests from allowed CORS methods when the CORS evaluation is successful. <br />Type: String<br />Default: None | 
| Access-Control-Allow-Origin | The location of the allowed origin. Amazon S3 will only send the `Access-Control-Allow-Origin` response header when the CORS evaluation is successful. If the request origin matches `'*'` in the CORS configuration's allowed origins then the `'*'` is returned in this response header instead of the original origin. <br />Type: String<br />Default: None | 
|  Access-Control-Expose-Headers | A list that allows a server to identify a response header that exposes access for applications when the CORS evaluation is successful.<br />Type: String<br />Default: None | 
| Access-Control-Max-Age | The time in seconds that your browser can cache the response for a CORS pre-flight request as identified by the resource, the HTTP method, and the origin. The `Access-Control-Max-Age` response header is only returned when the CORS evaluation is successful. <br />Type: Integer<br />Default: None | 
|  Vary | A list that indicates which request headers the CORS evaluation result varies on. The `Vary` response header is only returned when the CORS evaluation is successful. <br />Type: String<br />Default: None | 
| Content-Length | The length in bytes of the body in the response.<br />Type: String<br />Default: None | 
| Content-Type | The MIME type of the content. For example, `Content-Type: text/html; charset=utf-8`. <br />Type: String<br />Default: None | 
| Connection | A value that specifies whether the connection to the server is open or closed.<br />Type: Enum<br />Valid Values: `open` \| `close`<br />Default: None | 
| Date | The date and time that Amazon S3 responded; for example, Wed, 01 Mar 2006 12:00:00 GMT.<br />Type: String<br />Default: None | 
| ETag  | The entity tag (ETag) represents a specific version of the object. The ETag reflects changes only to the contents of an object, not its metadata. The ETag might or might not be an MD5 digest of the object data. Whether or not it is depends on how the object was created and how it is encrypted, as follows:+  Objects created through the AWS Management Console or by the `PUT` Object, `POST Object`, or `Copy` operation:     Objects that are plaintext or encrypted by server-side encryption with Amazon S3 managed keys (SSE-S3) have ETags that are an MD5 digest of their data.     Objects encrypted by server-side encryption with customer-provided keys (SSE-C) or AWS Key Management Service (AWS KMS) keys (SSE-KMS) have ETags that are not an MD5 digest of their object data.    <br />+  Objects created by either the Multipart Upload or Upload Part Copy operation have ETags that are not MD5 digests, regardless of the method of encryption. <br />Type: String | 
| Server | The name of the server that created the response.<br />Type: String<br />Default: `AmazonS3`  | 
| x-amz-delete-marker | A value that specifies whether the object returned was (`true`) or was not (`false`) a delete marker.<br />Type: Boolean<br />Valid Values: `true` \| `false`<br />Default: false | 
| x-amz-id-2 | A special token that is used together with the `x-amz-request-id` header to help AWS troubleshoot problems. For information about Support using these request IDs, see [Troubleshooting Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/troubleshooting.html#get-request-ids).<br />Type: String<br />Default: None | 
| x-amz-request-id | A value created by Amazon S3 that uniquely identifies the request. This value is used together with the `x-amz-id-2` header to help AWS troubleshoot problems. For information about Support using these request IDs, see [Troubleshooting Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/troubleshooting.html#get-request-ids).<br />Type: String<br />Default: None | 
| x-amz-server-side-encryption | The server-side encryption algorithm used when storing this object in Amazon S3 (for example, `AES256`, `aws:kms`). <br />Valid Values: `AES256` \| `aws:kms` | 
| x-amz-version-id | The version of the object. When you enable versioning, Amazon S3 generates a random number for objects added to a bucket. The value is UTF-8 encoded and URL ready. When you `PUT` an object in a bucket where versioning has been suspended, the version ID is always `null`.<br />Type: String<br />Valid Values: `null` \| any URL-ready, UTF-8 encoded string<br />Default: null | 

### Common request headers

The following table describes headers that can be used by various types of Amazon S3 REST requests.

| Header Name | Description | 
| --- | --- | 
| Authorization | The information required for request authentication. For more information, go to [The Authentication Header](https://docs.aws.amazon.com/AmazonS3/latest/userguide/RESTAuthentication.html#ConstructingTheAuthenticationHeader) in the *Amazon Simple Storage Service Developer Guide*. For anonymous requests this header is not required. | 
|  Access-Control-Request-Method  | A list of HTTP methods that is sent as a pre-flight CORS request. If the pre-flight CORS evaluation is successful, then the specified methods are allowed to be used in the following CORS request. | 
| Content-Length | Length of the message (without the headers) according to RFC 2616. This header is required for PUTs and operations that load XML, such as logging and ACLs. | 
| Content-Type | The content type of the resource in case the request has content in the body. Example: `text/plain` | 
| Content-MD5 | The base64 encoded 128-bit MD5 digest of the message (without the headers) according to RFC 1864. This header can be used as a message integrity check to verify that the data is the same data that was originally sent. Although it is optional, we recommend using the Content-MD5 mechanism as an end-to-end integrity check. For more information about REST request authentication, go to [REST Authentication](https://docs.aws.amazon.com/AmazonS3/latest/userguide/RESTAuthentication.html?r=1821) in the *Amazon Simple Storage Service Developer Guide*. | 
| Date | The date that can be used to create the signature contained in the `Authorization` header. If the `Date` header is to be used for signing it must be specified in the ISO 8601 basic format. In this case, the `x-amz-date` header is not needed. Note that when `x-amz-date` is present, it always overrides the value of the `Date` header.<br />If the Date header is not used for signing, it can be one of the full date formats specified by [RFC 2616](http://tools.ietf.org/html/rfc2616#section-3.3), section 3.3. For example, the date/time `Wed, 01 Mar 2006 12:00:00 GMT` is a valid date/time header for use with Amazon S3. <br />If you are using the `Date` header for signing, then it must be in the ISO 8601 basic `YYYYMMDD'T'HHMMSS'Z'` format.<br />If `Date` is specified but is not in ISO 8601 basic format, then you must also include the `x-amz-date` header. If `Date` is specified in ISO 8601 basic format, then this is sufficient for signing requests and you do not need the `x-amz-date` header. For more information, see [Handling Dates in Signature Version 4](https://docs.aws.amazon.com/general/latest/gr/sigv4-date-handling.html) in the *Amazon Web Services Glossary*.  | 
| Expect  | When your application uses 100-continue, it does not send the request body until it receives an acknowledgment. If the message is rejected based on the headers, the body of the message is not sent. This header can be used only if you are sending a body.<br />Valid Values: 100-continue | 
| Host | For path-style requests, the value is `s3.amazonaws.com`. For virtual-style requests, the value is `BucketName.s3.amazonaws.com`. For more information, go to [Virtual Hosting](https://docs.aws.amazon.com/AmazonS3/latest/userguide/VirtualHosting.html) in the *Amazon Simple Storage Service User Guide*. <br />This header is required for HTTP 1.1 (most toolkits add this header automatically); optional for HTTP/1.0 requests. | 
|  Origin  | An endpoint that specifies the server name of the initial requester. | 
| x-amz-content-sha256 | When using signature version 4 to authenticate request, this header provides a hash of the request payload. For more information see [Signature Calculations for the Authorization Header: Transferring Payload in a Single Chunk (AWS Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sig-v4-header-based-auth.html). When uploading object in chunks, you set the value to `STREAMING-AWS4-HMAC-SHA256-PAYLOAD` to indicate that the seed signature in the `Authorization` header covers only the headers and that the payload is sent in chunks, each with its own chunk signature. For more information, see [Signature Calculations for the Authorization Header: Transferring Payload in Multiple Chunks (Chunked Upload) (AWS Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-streaming.html).  | 
| x-amz-date | The date used to create the signature in the Authorization header. The format must be ISO 8601 basic in the `YYYYMMDD'T'HHMMSS'Z'` format. For example, the date/time `20170210T120000Z` is a valid `x-amz-date` for use with Amazon S3.<br />`x-amz-date` is optional for all requests; it can be used to override the date used for signing requests. If the `Date` header is specified in the ISO 8601 basic format, then `x-amz-date` is not needed. When `x-amz-date` is present, it always overrides the value of the `Date` header. For more information, see [Handling Dates in Signature Version 4](https://docs.aws.amazon.com/general/latest/gr/sigv4-date-handling.html) in the *Amazon Web Services Glossary*.  | 
| x-amz-security-token | This header can be used in the following scenarios:+  To provide security tokens for Amazon DevPay operations - Each request that uses Amazon DevPay requires two `x-amz-security-token` headers: one for the product token and one for the user token. When Amazon S3 receives an authenticated request, it compares the computed signature with the provided signature. Improperly formatted multi-value headers that are used to calculate a signature can cause authentication issues. <br />+  To provide a security token when using temporary security credentials - When making requests using temporary security credentials that you obtained from IAM, you must provide a security token by using this header. To learn more about temporary security credentials, see [Making Requests](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MakingRequests.html).  <br />This header is required for requests that use Amazon DevPay and requests that are signed by using temporary security credentials. | 

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTCommonResponseHeaders.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTCommonResponseHeaders.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTCommonRequestHeaders.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTCommonRequestHeaders.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15): merged as "Common request headers" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/get-request-ids.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this guide is borrowed because it shows the `x-amz-request-id` and `x-amz-id-2` response headers that the table below describes.
- Corrected from the official docs: the source says "to indicate that the signature covers only headers and that there is no payload."; https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-streaming.html (retrieved 2026-12-02) shows that every chunk carries a `chunk-signature` calculated from its own data.

## Related

- [s3-developer](./README.md)
- [What is Amazon S3?](./welcome.md)
- [Making requests](./makingrequests.md)
- [Making requests using the REST API](./restapi.md)
