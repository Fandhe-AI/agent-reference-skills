---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/BucketPayerValues.html
---

# Retrieving the requestPayment configuration using the REST API

## Signature / Usage

You can determine the `Payer` value that is set on a bucket by requesting the resource `requestPayment`.

**To return the requestPayment resource**

- Use a GET request to obtain the `requestPayment` resource, as shown in the following request.

  Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed; the request line is `GET /?requestPayment HTTP/1.1` with a leading `/` in the request target; the source omitted it.

  ```http
  GET /?requestPayment HTTP/1.1
  Host: {{[BucketName]}}.s3.amazonaws.com
  Date: Wed, 01 Mar 2009 12:00:00 GMT
  Authorization: AWS {{[Signature]}}
  ```

If the request succeeds, Amazon S3 returns a response similar to the following.

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```http
HTTP/1.1 200 OK
x-amz-id-2: [id]
x-amz-request-id: [request_id]
Date: Wed, 01 Mar 2009 12:00:00 GMT
Content-Type: [type]
Content-Length: [length]
Connection: close
Server: AmazonS3

<?xml version="1.0" encoding="UTF-8"?>
<RequestPaymentConfiguration xmlns="http://s3.amazonaws.com/doc/2006-03-01/">
<Payer>Requester</Payer>
</RequestPaymentConfiguration>
```

This response shows that the `payer` value is set to `Requester`.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/BucketPayerValues.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/BucketPayerValues.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the Markdown twin of the source puts display line numbers (`1.`, `2.`, ...) at the start of every line of 2 code blocks; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- Adapted (not in the official docs): the request target is written `/?requestPayment` so that the request line is well-formed.

## Related

- [working-with-general-purpose-buckets](./README.md)
- [requesterpaysexamples](./requesterpaysexamples.md)
- [objectsinrequesterpaysbuckets](./objectsinrequesterpaysbuckets.md)
