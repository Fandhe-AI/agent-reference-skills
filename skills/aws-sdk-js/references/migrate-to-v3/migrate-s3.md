---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/migrate-s3.html
---

# Amazon S3 considerations

## Signature / Usage

### Amazon S3 multipart upload

In v2, the Amazon S3 client contains an [`upload()`](https://docs.aws.amazon.com/AWSJavaScriptSDK/latest/AWS/S3.html#upload-property) operation that supports uploading large objects with [multipart upload feature offered by Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html).

In v3, the [` @aws-sdk/lib-storage`](https://github.com/aws/aws-sdk-js-v3/blob/main/lib/lib-storage) package is available. It supports all the features offered in the v2 `upload()` operation and supports both Node.js and browsers runtime.

### Amazon S3 presigned URL

In v2, the Amazon S3 client contains the [`getSignedUrl()`](https://docs.aws.amazon.com/AWSJavaScriptSDK/latest/AWS/S3.html#getSignedUrl-property) and [`getSignedUrlPromise()`](https://docs.aws.amazon.com/AWSJavaScriptSDK/latest/AWS/S3.html#getSignedUrlPromise-property) operations to generate an URL that users can use to upload or download objects from Amazon S3.

In v3, the [` @aws-sdk/s3-request-presigner`](https://github.com/aws/aws-sdk-js-v3/tree/main/packages/s3-request-presigner) package is available. This package contains the functions for both `getSignedUrl()` and ` getSignedUrlPromise()` operations. This [blog post](https://aws.amazon.com/blogs/developer/generate-presigned-url-modular-aws-sdk-javascript/) discusses the details of this package.

### Amazon S3 region redirects

If an incorrect region is passed to the Amazon S3 client and a subsequent ` PermanentRedirect` (status 301) error is thrown, the Amazon S3 client in v3 supports region redirects (previously known as the Amazon S3 Global Client in v2). You can use the [`followRegionRedirects`](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/Package/-aws-sdk-middleware-sdk-s3/Interface/S3InputConfig/) flag in the client configuration to make the Amazon S3 client follow region redirects and support its function as a global client.

> [!NOTE]
> Note that this feature can result in additional latency as failed requests are retried with a corrected region when receiving a `PermanentRedirect` error with status 301. This feature should only be used if you do not know the region of your bucket(s) ahead of time.

### Amazon S3 streaming and buffered responses

The v3 SDK prefers not to buffer potentially large responses. This is commonly encountered in the Amazon S3 `GetObject` operation, which returned a `Buffer` in v2, but returns a `Stream` in v3.

For Node.js, you must consume the stream or garbage collect the client or its request handler to keep the connections open to new traffic by freeing sockets.

```typescript
// v2
const get = await s3.getObject({ ... }).promise(); // this buffers consumes the stream already.
```

```typescript
// v3, consume the stream to free the socket
const get = await s3.getObject({ ... }); // object .Body has unconsumed stream
const str = await get.Body.transformToString(); // consumes the stream

// other ways to consume the stream include writing it to a file,
// passing it to another consumer like an upload, or buffering to
// a string or byte array.
```

For more information, see section on [socket exhaustion](https://github.com/aws/aws-sdk-js-v3/blob/main/supplemental-docs/CLIENTS.md#request-handler-requesthandler).

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/migrate-s3.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/migrate-s3.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- Mechanical change (MD030, MD037, MD039): extra spaces after list markers, inside link text and inside bold markers (`**Save **`) were removed; the wording is unchanged.
- Boundary: the Amazon S3 here is AWS. Cloudflare R2, Google Cloud Storage and Supabase Storage are covered by the `cloudflare-storage`, `gcp-storage` and `supabase` skills. The S3 API itself is covered by the `aws-s3` skill.

## Related

- [migrate-to-v3](./README.md)
- [Client constructors](./migrate-client-constructors.md)
- [Credential providers](./migrate-credential-providers.md)
- [DynamoDB document client](./migrate-dynamodb-doc-client.md)
- [Waiters and signers](./migrate-waiters-signers.md)
- [Notes on specific service clients](./migrate-service-client-notes.md)
