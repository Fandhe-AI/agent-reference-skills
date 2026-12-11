---
source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-authentication-HTTPPOST.html
---

# Authenticating Requests: Browser-Based Uploads Using POST (AWS Signature Version 4)

## Signature / Usage

Amazon S3 supports HTTP POST requests so that users can upload content directly to Amazon S3. Using HTTP POST to upload content simplifies uploads and reduces upload latency where users upload data to store in Amazon S3. This section describes how you authenticate HTTP POST requests. For more information about HTTP POST requests, how to create a form, create a POST policy, and an example, see [Browser-Based Uploads Using POST (AWS Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-UsingHTTPPOST.html).

To authenticate an HTTP POST request you do the following:

1. The form must include the following fields to provide signature and relevant information that Amazon S3 can use to re-calculate the signature upon receiving the request:

<table>
<thead>
  <tr><th>Element Name</th><th>Description</th></tr>
</thead>
<tbody>
  <tr><td><code>policy</code></td><td>The Base64-encoded security policy that describes what is permitted in the request. For signature calculation this policy is the string you sign. Amazon S3 must get this policy so it can re-calculate the signature.</td></tr>
  <tr><td><code>x-amz-algorithm</code></td><td>The signing algorithm used. For AWS Signature Version 4, the value is <code>AWS4-HMAC-SHA256</code>.</td></tr>
  <tr><td><code>x-amz-credential</code></td><td>In addition to your access key ID, this provides scope information you used in calculating the signing key for signature calculation. <br />It is a string of the following form:<br /><code>&lt;your-access-key-id&gt;/&lt;date&gt;/&lt;aws-region&gt;/&lt;aws-service&gt;/aws4_request </code><br />For example:<br /> <code> AKIAIOSFODNN7EXAMPLE/20130728/us-east-1/s3/aws4_request</code>. . <br />For Amazon S3, the <i>aws-service</i> string is <code>s3</code>. For a list of Amazon S3 <code>aws-region</code> strings, see <a href="https://docs.aws.amazon.com/general/latest/gr/rande.html#s3_region">Regions and Endpoints</a> in the <i>AWS General Reference</i>. </td></tr>
  <tr><td><code>x-amz-date</code></td><td>It is the date value in ISO8601 format. For example, <code>20130728T000000Z</code>. <br />It is the same date you used in creating the signing key. This must also be the same value you provide in the policy (<code>x-amz-date</code>) that you signed. </td></tr>
  <tr><td><code>x-amz-signature</code></td><td>(AWS Signature Version 4) The HMAC-SHA256 hash of the security policy. <br />For more information on options for the signature, see <a href="https://docs.aws.amazon.com/general/latest/gr/sigv4-add-signature-to-request.html">Add the signature to the HTTP request</a> in the <i>AWS General Reference</i>.</td></tr>
</tbody>
</table>

1. The POST policy must include the following elements:

<table>
<thead>
  <tr><th>Element Name</th><th>Description</th></tr>
</thead>
<tbody>
  <tr><td><code>x-amz-algorithm</code></td><td> The signing algorithm that you used to calculation the signature. For AWS Signature Version 4, the value is <code>AWS4-HMAC-SHA256</code>. </td></tr>
  <tr><td><code>x-amz-credential</code></td><td>In addition to your access key ID, this provides scope information you used in calculating the signing key for signature calculation. <br />It is a string of the following form:<br /><code>&lt;your-access-key-id&gt;/&lt;date&gt;/&lt;aws-region&gt;/&lt;aws-service&gt;/aws4_request </code><br />For example, <br /> <code> AKIAIOSFODNN7EXAMPLE/20130728/us-east-1/s3/aws4_request</code>. . </td></tr>
  <tr><td><code>x-amz-date</code></td><td> The date value specified in the ISO8601 formatted string. For example, "20130728T000000Z". The date must be the same that you used in creating the signing key for signature calculation. </td></tr>
</tbody>
</table>

1. For signature calculation the POST policy is the string to sign.

### Calculating a Signature

 The following diagram illustrates the signature calculation process. 

**To Calculate a signature**

1. Create a policy using UTF-8 encoding.

1. Convert the UTF-8-encoded policy to Base64. The result is the string to sign.

1. Create the signature as an HMAC-SHA256 hash of the string to sign. You will provide the signing key as key to the hash function.

1. Encode the signature by using hex encoding.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-post-example.html

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```json
{ "expiration": "2015-12-30T12:00:00.000Z",
  "conditions": [
    {"bucket": "sigv4examplebucket"},
    ["starts-with", "$key", "user/user1/"],
    {"acl": "public-read"},
    {"success_action_redirect": "http://sigv4examplebucket.s3.amazonaws.com/successful_upload.html"},
    ["starts-with", "$Content-Type", "image/"],
    {"x-amz-meta-uuid": "14365123651274"},
    {"x-amz-server-side-encryption": "AES256"},
    ["starts-with", "$x-amz-meta-tag", ""],

    {"x-amz-credential": "AKIAIOSFODNN7EXAMPLE/20151229/us-east-1/s3/aws4_request"},
    {"x-amz-algorithm": "AWS4-HMAC-SHA256"},
    {"x-amz-date": "20151229T000000Z" }
  ]
}
```

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-post-example.html

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```xml
<html>
  <head>
    
    <meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />
    
  </head>
  <body>

  <form action="http://sigv4examplebucket.s3.amazonaws.com/" method="post" enctype="multipart/form-data">
    Key to upload: 
    <input type="input"  name="key" value="user/user1/${filename}" /><br />
    <input type="hidden" name="acl" value="public-read" />
    <input type="hidden" name="success_action_redirect" value="http://sigv4examplebucket.s3.amazonaws.com/successful_upload.html" />
    Content-Type: 
    <input type="input"  name="Content-Type" value="image/jpeg" /><br />
    <input type="hidden" name="x-amz-meta-uuid" value="14365123651274" /> 
    <input type="hidden" name="x-amz-server-side-encryption" value="AES256" /> 
    <input type="text"   name="X-Amz-Credential" value="AKIAIOSFODNN7EXAMPLE/20151229/us-east-1/s3/aws4_request" />
    <input type="text"   name="X-Amz-Algorithm" value="AWS4-HMAC-SHA256" />
    <input type="text"   name="X-Amz-Date" value="20151229T000000Z" />

    Tags for File: 
    <input type="input"  name="x-amz-meta-tag" value="" /><br />
    <input type="hidden" name="Policy" value='{{<Base64-encoded policy string>}}' />
    <input type="hidden" name="X-Amz-Signature" value="{{<signature-value>}}" />
    File: 
    <input type="file"   name="file" /> <br />
    <!-- The elements after this will be ignored -->
    <input type="submit" name="submit" value="Upload to Amazon S3" />
  </form>
  
</html>
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-authentication-HTTPPOST.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-authentication-HTTPPOST.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15)
- Adapted (not in the official docs): the Markdown twin of the page that the snippet is taken from puts display line numbers (`1.`, `2.`, ...) at the start of every line of 2 code blocks; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-post-example.html (retrieved 2026-12-02): the source page has no code, so the Signature Version 4 sample POST policy and form from the related page "Example: Browser-Based Upload using HTTP POST (Using AWS Signature Version 4)" are borrowed. The earlier borrowed `RESTObjectPOST` request used the Signature Version 2 fields (`AWSAccessKeyId`, `Signature`) and was replaced.
- The diagram referenced by "The following diagram illustrates the signature calculation process." is not reproduced.

## Related

- [s3-developer](./README.md)
- [Browser-Based Uploads Using POST (AWS Signature Version 4)](./sigv4-usinghttppost.md)
- [POST Object](./restobjectpost.md)
- [Authenticating Requests (AWS Signature Version 4)](./sig-v4-authenticating-requests.md)
