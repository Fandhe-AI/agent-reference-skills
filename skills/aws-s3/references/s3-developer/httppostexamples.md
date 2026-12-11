---
source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/HTTPPOSTExamples.html
---

# Upload examples (AWS signature version 2)

## Signature / Usage

> [!NOTE]
> The request authentication discussed in this section is based on AWS Signature Version 2, a protocol for authenticating inbound API requests to AWS services.
> Amazon S3 now supports Signature Version 4, a protocol for authenticating inbound API requests to AWS services, in all AWS Regions. At this time, AWS Regions created before January 30, 2014 will continue to support the previous protocol, Signature Version 2. Any new regions after January 30, 2014 will support only Signature Version 4 and therefore all requests to those regions must be made with Signature Version 4. For more information, see [Examples: Browser-Based Upload using HTTP POST (Using AWS Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/API/sigv4-post-example.html) in the *Amazon Simple Storage Service API Reference*.

### File upload

This example shows the complete process for constructing a policy and form that can be used to upload a file attachment.

#### Policy and form construction

The following policy supports uploads to Amazon S3 for the awsexamplebucket1 bucket.

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```json
{ "expiration": "2007-12-01T12:00:00.000Z",
  "conditions": [
    {"bucket": "awsexamplebucket1"},
    ["starts-with", "$key", "user/eric/"],
    {"acl": "public-read"},
    {"success_action_redirect": "https://awsexamplebucket1.s3.us-west-1.amazonaws.com/successful_upload.html"},
    ["starts-with", "$Content-Type", "image/"],
    {"x-amz-meta-uuid": "14365123651274"},
    ["starts-with", "$x-amz-meta-tag", ""]
  ]
}
```

This policy requires the following:
- The upload must occur before 12:00 UTC on December 1, 2007.
- The content must be uploaded to the awsexamplebucket1 bucket.
- The key must start with "user/eric/".
- The ACL is set to public-read.
- The success\_action\_redirect is set to https://awsexamplebucket1.s3.us-west-1.amazonaws.com/successful\_upload.html.
- The object is an image file.
- The x-amz-meta-uuid tag must be set to 14365123651274.
- The x-amz-meta-tag can contain any value.

The following form supports a POST request to the awsexamplebucket1 bucket that uses this policy.

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed; the form `action` host is `awsexamplebucket1`, the bucket of the policy.

```xml
<html>
  <head>
    ...
    <meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />
    ...
  </head>
  <body>
  ...
  <form action="https://awsexamplebucket1.s3.us-west-1.amazonaws.com/" method="post" enctype="multipart/form-data">
    Key to upload: <input type="input" name="key" value="user/eric/" /><br />
    <input type="hidden" name="acl" value="public-read" />
    <input type="hidden" name="success_action_redirect" value="https://awsexamplebucket1.s3.us-west-1.amazonaws.com/successful_upload.html" />
    Content-Type: <input type="input" name="Content-Type" value="image/jpeg" /><br />
    <input type="hidden" name="x-amz-meta-uuid" value="14365123651274" />
    Tags for File: <input type="input" name="x-amz-meta-tag" value="" /><br />
    <input type="hidden" name="AWSAccessKeyId" value="AKIAIOSFODNN7EXAMPLE" />
    <input type="hidden" name="Policy" value="POLICY" />
    <input type="hidden" name="Signature" value="SIGNATURE" />
    File: <input type="file" name="file" /> <br />
    <!-- The elements after this will be ignored -->
    <input type="submit" name="submit" value="Upload to Amazon S3" />
  </form>
  ...
</html>
```

#### Sample response

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```http
HTTP/1.1 303 Redirect
x-amz-request-id: 1AEE782442F35865
x-amz-id-2: cxzFLJRatFHy+NGtaDFRR8YvI9BHmgLxjvJzNiGGICARZ/mVXHj7T+qQKhdpzHFh
Content-Type: application/xml
Date: Wed, 14 Nov 2007 21:21:33 GMT
Connection: close
Location: https://awsexamplebucket1.s3.us-west-1.amazonaws.com/successful_upload.html?bucket=awsexamplebucket1&key=user/eric/MyPicture.jpg&etag=&quot;39d459dfbc0faabbb5e179358dfb94c3&quot;
Server: AmazonS3
```

### Text area upload

The following example shows the complete process for constructing a policy and form to upload a text area. Uploading a text area is useful for submitting user-created content, such as blog postings.

#### Policy and form construction

The following policy supports text area uploads to Amazon S3 for the awsexamplebucket1 bucket.

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```json
{ "expiration": "2007-12-01T12:00:00.000Z",
  "conditions": [
    {"bucket": "awsexamplebucket1"},
    ["starts-with", "$key", "user/eric/"],
    {"acl": "public-read"},
    {"success_action_redirect": "https://awsexamplebucket1.s3.us-west-1.amazonaws.com/new_post.html"},
    ["eq", "$Content-Type", "text/html"],
    {"x-amz-meta-uuid": "14365123651274"},
    ["starts-with", "$x-amz-meta-tag", ""]
  ]
}
```

This policy requires the following:
- The upload must occur before 12:00 GMT on 2007-12-01.
- The content must be uploaded to the awsexamplebucket1 bucket.
- The key must start with "user/eric/".
- The ACL is set to public-read.
- The success\_action\_redirect is set to https://awsexamplebucket1.s3.us-west-1.amazonaws.com/new\_post.html.
- The object is HTML text.
- The x-amz-meta-uuid tag must be set to 14365123651274.
- The x-amz-meta-tag can contain any value.

The following form supports a POST request to the awsexamplebucket1 bucket that uses this policy.

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed; the form `action` host is `awsexamplebucket1`, the bucket of the policy.

```xml
<html>
  <head>
    ...
    <meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />
    ...
  </head>
  <body>
  ...
  <form action="https://awsexamplebucket1.s3.us-west-1.amazonaws.com/" method="post" enctype="multipart/form-data">
    Key to upload: <input type="input" name="key" value="user/eric/" /><br />
    <input type="hidden" name="acl" value="public-read" />
    <input type="hidden" name="success_action_redirect" value="https://awsexamplebucket1.s3.us-west-1.amazonaws.com/new_post.html" />
    <input type="hidden" name="Content-Type" value="text/html" />
    <input type="hidden" name="x-amz-meta-uuid" value="14365123651274" />
    Tags for File: <input type="input" name="x-amz-meta-tag" value="" /><br />
    <input type="hidden" name="AWSAccessKeyId" value="AKIAIOSFODNN7EXAMPLE" />
    <input type="hidden" name="Policy" value="POLICY" />
    <input type="hidden" name="Signature" value="SIGNATURE" />
    Entry: <textarea name="file" cols="60" rows="10">

Your blog post goes here.

    </textarea><br />
    <!-- The elements after this will be ignored -->
    <input type="submit" name="submit" value="Upload to Amazon S3" />
  </form>
  ...
</html>
```

#### Sample response

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```http
HTTP/1.1 303 Redirect
x-amz-request-id: 1AEE782442F35865
x-amz-id-2: cxzFLJRatFHy+NGtaDFRR8YvI9BHmgLxjvJzNiGGICARZ/mVXHj7T+qQKhdpzHFh
Content-Type: application/xml
Date: Wed, 14 Nov 2007 21:21:33 GMT
Connection: close
Location: https://awsexamplebucket1.s3.us-west-1.amazonaws.com/new_post.html?bucket=awsexamplebucket1&key=user/eric/NewEntry.html&etag=40c3271af26b7f1672e41b8a274d28d4
Server: AmazonS3
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/HTTPPOSTExamples.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/HTTPPOSTExamples.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15)
- Adapted (not in the official docs): the Markdown twin of the source puts display line numbers (`1.`, `2.`, ...) at the start of every line of 6 code blocks; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- The "Topics" link list of the source was omitted as a pure link list.
- Signature Version 2 is being turned off (deprecated) in Amazon S3 and new implementations should use Signature Version 4; https://docs.aws.amazon.com/AmazonS3/latest/developerguide/specify-signature-version.html (retrieved 2026-12-02) states that "Signature Version 2 is being turned off (deprecated) in Amazon S3." This page documents the Signature Version 2 protocol as the source does.
- The examples intentionally make the uploaded object publicly readable (`public-read` ACL), so anyone can read it; in production keep the object private and grant access with narrower permissions.
- The access key ID in the examples is the AWS documentation placeholder `AKIAIOSFODNN7EXAMPLE` and the signature values are example values, not real credentials.
- Omitted: the Base64-encoded policies of both examples and the sentences that give an example signature for them, because each Base64 value decodes to a policy for the `johnsmith` bucket, not to the JSON policy shown for `awsexamplebucket1`; the source gives no Base64 value or signature for the policies shown.
- Omitted: the "Sample request" sections of both examples (the introduction and the request), because the requests carry the same mismatched Base64 policy and its signature; the text area request also starts with a one-hyphen boundary (`-178521717625888`) and the key `ser/eric/NewEntry.html`, which the policy's `user/eric/` prefix rejects.
- Corrected from the official docs: the source says "amzn-s3-demo-bucket"; for the sentence before each form and each form `action`, the same page (https://docs.aws.amazon.com/AmazonS3/latest/developerguide/HTTPPOSTExamples.html, retrieved 2026-12-02) says that the policy "supports uploads to Amazon S3 for the awsexamplebucket1 bucket" and its `bucket` condition is `awsexamplebucket1`.

## Related

- [s3-developer](./README.md)
- [Browser-based uploads using POST (AWS signature version 2)](./usinghttppost.md)
- [HTML forms (AWS signature version 2)](./httppostforms.md)
- [POST with adobe flash (AWS signature version 2)](./httppostflash.md)
