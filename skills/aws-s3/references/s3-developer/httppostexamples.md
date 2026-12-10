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

```json
 1. { "expiration": "2007-12-01T12:00:00.000Z",
 2.   "conditions": [
 3.     {"bucket": "awsexamplebucket1"},
 4.     ["starts-with", "$key", "user/eric/"],
 5.     {"acl": "public-read"},
 6.     {"success_action_redirect": "https://awsexamplebucket1.s3.us-west-1.amazonaws.com/successful_upload.html"},
 7.     ["starts-with", "$Content-Type", "image/"],
 8.     {"x-amz-meta-uuid": "14365123651274"},
 9.     ["starts-with", "$x-amz-meta-tag", ""]
10.   ]
11. }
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

Adapted (not in the official docs): the form `action` host is `awsexamplebucket1`, the bucket of the policy.

```xml
 1. <html>
 2.   <head>
 3.     ...
 4.     <meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />
 5.     ...
 6.   </head>
 7.   <body>
 8.   ...
 9.   <form action="https://awsexamplebucket1.s3.us-west-1.amazonaws.com/" method="post" enctype="multipart/form-data">
10.     Key to upload: <input type="input" name="key" value="user/eric/" /><br />
11.     <input type="hidden" name="acl" value="public-read" />
12.     <input type="hidden" name="success_action_redirect" value="https://awsexamplebucket1.s3.us-west-1.amazonaws.com/successful_upload.html" />
13.     Content-Type: <input type="input" name="Content-Type" value="image/jpeg" /><br />
14.     <input type="hidden" name="x-amz-meta-uuid" value="14365123651274" />
15.     Tags for File: <input type="input" name="x-amz-meta-tag" value="" /><br />
16.     <input type="hidden" name="AWSAccessKeyId" value="AKIAIOSFODNN7EXAMPLE" />
17.     <input type="hidden" name="Policy" value="POLICY" />
18.     <input type="hidden" name="Signature" value="SIGNATURE" />
19.     File: <input type="file" name="file" /> <br />
20.     <!-- The elements after this will be ignored -->
21.     <input type="submit" name="submit" value="Upload to Amazon S3" />
22.   </form>
23.   ...
24. </html>
```

#### Sample response

```http
1. HTTP/1.1 303 Redirect
2. x-amz-request-id: 1AEE782442F35865
3. x-amz-id-2: cxzFLJRatFHy+NGtaDFRR8YvI9BHmgLxjvJzNiGGICARZ/mVXHj7T+qQKhdpzHFh
4. Content-Type: application/xml
5. Date: Wed, 14 Nov 2007 21:21:33 GMT
6. Connection: close
7. Location: https://awsexamplebucket1.s3.us-west-1.amazonaws.com/successful_upload.html?bucket=awsexamplebucket1&key=user/eric/MyPicture.jpg&etag=&quot;39d459dfbc0faabbb5e179358dfb94c3&quot;
8. Server: AmazonS3
```

### Text area upload

The following example shows the complete process for constructing a policy and form to upload a text area. Uploading a text area is useful for submitting user-created content, such as blog postings.

#### Policy and form construction

The following policy supports text area uploads to Amazon S3 for the awsexamplebucket1 bucket.

```json
 1. { "expiration": "2007-12-01T12:00:00.000Z",
 2.   "conditions": [
 3.     {"bucket": "awsexamplebucket1"},
 4.     ["starts-with", "$key", "user/eric/"],
 5.     {"acl": "public-read"},
 6.     {"success_action_redirect": "https://awsexamplebucket1.s3.us-west-1.amazonaws.com/new_post.html"},
 7.     ["eq", "$Content-Type", "text/html"],
 8.     {"x-amz-meta-uuid": "14365123651274"},
 9.     ["starts-with", "$x-amz-meta-tag", ""]
10.   ]
11. }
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

Adapted (not in the official docs): the form `action` host is `awsexamplebucket1`, the bucket of the policy.

```xml
 1. <html>
 2.   <head>
 3.     ...
 4.     <meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />
 5.     ...
 6.   </head>
 7.   <body>
 8.   ...
 9.   <form action="https://awsexamplebucket1.s3.us-west-1.amazonaws.com/" method="post" enctype="multipart/form-data">
10.     Key to upload: <input type="input" name="key" value="user/eric/" /><br />
11.     <input type="hidden" name="acl" value="public-read" />
12.     <input type="hidden" name="success_action_redirect" value="https://awsexamplebucket1.s3.us-west-1.amazonaws.com/new_post.html" />
13.     <input type="hidden" name="Content-Type" value="text/html" />
14.     <input type="hidden" name="x-amz-meta-uuid" value="14365123651274" />
15.     Tags for File: <input type="input" name="x-amz-meta-tag" value="" /><br />
16.     <input type="hidden" name="AWSAccessKeyId" value="AKIAIOSFODNN7EXAMPLE" />
17.     <input type="hidden" name="Policy" value="POLICY" />
18.     <input type="hidden" name="Signature" value="SIGNATURE" />
19.     Entry: <textarea name="file" cols="60" rows="10">
20. 
21. Your blog post goes here.
22. 
23.     </textarea><br />
24.     <!-- The elements after this will be ignored -->
25.     <input type="submit" name="submit" value="Upload to Amazon S3" />
26.   </form>
27.   ...
28. </html>
```

#### Sample response

```http
1. HTTP/1.1 303 Redirect
2. x-amz-request-id: 1AEE782442F35865
3. x-amz-id-2: cxzFLJRatFHy+NGtaDFRR8YvI9BHmgLxjvJzNiGGICARZ/mVXHj7T+qQKhdpzHFh
4. Content-Type: application/xml
5. Date: Wed, 14 Nov 2007 21:21:33 GMT
6. Connection: close
7. Location: https://awsexamplebucket1.s3.us-west-1.amazonaws.com/new_post.html?bucket=awsexamplebucket1&key=user/eric/NewEntry.html&etag=40c3271af26b7f1672e41b8a274d28d4
8. Server: AmazonS3
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/HTTPPOSTExamples.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/HTTPPOSTExamples.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15)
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
