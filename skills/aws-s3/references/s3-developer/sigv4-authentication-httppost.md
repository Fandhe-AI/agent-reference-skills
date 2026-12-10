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

A POST policy and a form that authenticate a request with AWS Signature Version 4 (the form fields `X-Amz-Credential`, `X-Amz-Algorithm`, `X-Amz-Date`, `Policy` and `X-Amz-Signature`):

```json
 1. { "expiration": "2015-12-30T12:00:00.000Z",
 2.   "conditions": [
 3.     {"bucket": "sigv4examplebucket"},
 4.     ["starts-with", "$key", "user/user1/"],
 5.     {"acl": "public-read"},
 6.     {"success_action_redirect": "http://sigv4examplebucket.s3.amazonaws.com/successful_upload.html"},
 7.     ["starts-with", "$Content-Type", "image/"],
 8.     {"x-amz-meta-uuid": "14365123651274"},
 9.     {"x-amz-server-side-encryption": "AES256"},
10.     ["starts-with", "$x-amz-meta-tag", ""],
11. 
12.     {"x-amz-credential": "AKIAIOSFODNN7EXAMPLE/20151229/us-east-1/s3/aws4_request"},
13.     {"x-amz-algorithm": "AWS4-HMAC-SHA256"},
14.     {"x-amz-date": "20151229T000000Z" }
15.   ]
16. }
```

```xml
 1. <html>
 2.   <head>
 3.     
 4.     <meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />
 5.     
 6.   </head>
 7.   <body>
 8. 
 9.   <form action="http://sigv4examplebucket.s3.amazonaws.com/" method="post" enctype="multipart/form-data">
10.     Key to upload: 
11.     <input type="input"  name="key" value="user/user1/${filename}" /><br />
12.     <input type="hidden" name="acl" value="public-read" />
13.     <input type="hidden" name="success_action_redirect" value="http://sigv4examplebucket.s3.amazonaws.com/successful_upload.html" />
14.     Content-Type: 
15.     <input type="input"  name="Content-Type" value="image/jpeg" /><br />
16.     <input type="hidden" name="x-amz-meta-uuid" value="14365123651274" /> 
17.     <input type="hidden" name="x-amz-server-side-encryption" value="AES256" /> 
18.     <input type="text"   name="X-Amz-Credential" value="AKIAIOSFODNN7EXAMPLE/20151229/us-east-1/s3/aws4_request" />
19.     <input type="text"   name="X-Amz-Algorithm" value="AWS4-HMAC-SHA256" />
20.     <input type="text"   name="X-Amz-Date" value="20151229T000000Z" />
21. 
22.     Tags for File: 
23.     <input type="input"  name="x-amz-meta-tag" value="" /><br />
24.     <input type="hidden" name="Policy" value='{{<Base64-encoded policy string>}}' />
25.     <input type="hidden" name="X-Amz-Signature" value="{{<signature-value>}}" />
26.     File: 
27.     <input type="file"   name="file" /> <br />
28.     <!-- The elements after this will be ignored -->
29.     <input type="submit" name="submit" value="Upload to Amazon S3" />
30.   </form>
31.   
32. </html>
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-authentication-HTTPPOST.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-authentication-HTTPPOST.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-post-example.html (retrieved 2026-12-02): the source page has no code, so the Signature Version 4 sample POST policy and form from the related page "Example: Browser-Based Upload using HTTP POST (Using AWS Signature Version 4)" are borrowed. The earlier borrowed `RESTObjectPOST` request used the Signature Version 2 fields (`AWSAccessKeyId`, `Signature`) and was replaced.
- The diagram referenced by "The following diagram illustrates the signature calculation process." is not reproduced.

## Related

- [s3-developer](./README.md)
- [Browser-Based Uploads Using POST (AWS Signature Version 4)](./sigv4-usinghttppost.md)
- [POST Object](./restobjectpost.md)
- [Authenticating Requests (AWS Signature Version 4)](./sig-v4-authenticating-requests.md)
