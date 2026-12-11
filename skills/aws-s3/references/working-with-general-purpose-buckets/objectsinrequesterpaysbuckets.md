---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/ObjectsinRequesterPaysBuckets.html
---

# Downloading objects from Requester Pays buckets

## Signature / Usage

Because requesters are charged for downloading data from Requester Pays buckets, the requests must contain a special parameter, `x-amz-request-payer`, which confirms that the requester knows that they will be charged for the download. To access objects in Requester Pays buckets, requests must include one of the following.

- For DELETE, GET, HEAD, POST, and PUT requests, include `x-amz-request-payer: requester` in the header
- For signed URLs, include `x-amz-request-payer=requester` in the request

If the request succeeds and the requester is charged, the response includes the header `x-amz-request-charged:requester`. If `x-amz-request-payer` is not in the request, Amazon S3 returns a 403 error and charges the bucket owner for the request.

> [!NOTE]
> Bucket owners do not need to add `x-amz-request-payer` to their requests.
>
> Ensure that you have included `x-amz-request-payer` and its value in your signature calculation. For more information, see [Using an Authorization Header](https://docs.aws.amazon.com/AmazonS3/latest/API/sigv4-auth-using-authorization-header.html) in the *Amazon S3 API Reference* .

### Using the REST API

**To download objects from a Requester Pays bucket**

- Use a `GET` request to download an object from a Requester Pays bucket, as shown in the following request.

  Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed; the request line is `GET /{{[destinationObject]}} HTTP/1.1`; the source put a space after the leading `/` and a space before the colon in the `x-amz-request-payer` header.

  ```http
  GET /{{[destinationObject]}} HTTP/1.1
  Host: {{[BucketName]}}.s3.amazonaws.com
  x-amz-request-payer: requester
  Date: Wed, 01 Mar 2009 12:00:00 GMT
  Authorization: AWS {{[Signature]}}
  ```

If the GET request succeeds and the requester is charged, the response includes `x-amz-request-charged:requester`.

Amazon S3 can return an `Access Denied` error for requests that try to get objects from a Requester Pays bucket. For more information, see [Error Responses](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html) in the *Amazon Simple Storage Service API Reference*.

### Using the AWS CLI

To download objects from a Requester Pays bucket using the AWS CLI, you specify `--request-payer requester` as part of your `get-object` request. For more information, see [get-object](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3api/get-object.html) in the *AWS CLI Reference*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/ObjectsinRequesterPaysBuckets.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/ObjectsinRequesterPaysBuckets.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the Markdown twin of the source puts display line numbers (`1.`, `2.`, ...) at the start of every line of 1 code block; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- Adapted (not in the official docs): the request target is written `/{{[destinationObject]}}` and the header is written `x-amz-request-payer: requester` (no space before the colon), so that the request is well-formed HTTP/1.1.

## Related

- [working-with-general-purpose-buckets](./README.md)
- [bucketpayervalues](./bucketpayervalues.md)
