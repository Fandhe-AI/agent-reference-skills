---
source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-HTTPPOSTConstructPolicy.html
---

# POST Policy

## Signature / Usage

The policy required for making authenticated requests using HTTP POST is a UTF-8 and base64-encoded document written in JavaScript Object Notation (JSON) that specifies conditions that the request must meet. Depending on how you design your policy document, you can control the access granularity per-upload, per-user, for all uploads, or according to other designs that meet your needs.

This section describes the POST policy. For example signature calculations using POST policy, see [Example: Browser-Based Upload using HTTP POST (Using AWS Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-post-example.html).

> [!NOTE]
> Although the policy document is optional, we highly recommend that you use one in order to control what is allowed in the request. If you make the bucket publicly writable, you have no control at all over which users can write to your bucket.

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

The POST policy always contains the `expiration` and `conditions` elements. The example policy uses two condition matching types (exact matching and starts-with matching). The following sections describe these elements.

### Expiration

The `expiration` element specifies the expiration date and time of the POST policy in ISO8601 GMT date format. For example, `2013-08-01T12:00:00.000Z` specifies that the POST policy is not valid after noon GMT on August 1, 2013.

### Condition Matching

Following is a table that describes condition matching types that you can use to specify POST policy conditions (described in the next section). Although you must specify at least one condition for each form field that you specify in the form, you can create more complex matching criteria by specifying multiple conditions for a form field.

|  Condition Match Type |  Description  |
| --- | --- |
| Exact Matches | The form field value must match the value specified. This example indicates that the ACL must be set to public-read:<pre>{"acl": "public-read" }</pre><br />This example is an alternate way to indicate that the ACL must be set to public-read:<pre>[ "eq", "$acl", "public-read" ]</pre> |
| Starts With | The value must start with the specified value. This example indicates that the object key must start with user/user1:<pre>["starts-with", "$key", "user/user1/"]</pre> |
| Matching Content-Types in a Comma-Separated List | Content-Types values for a `starts-with` condition that include commas are interpreted as lists. Each value in the list must meet the condition for the whole condition to pass. For example,given the following condition:<pre>["starts-with", "$Content-Type", "image/"]</pre><br />The following value would pass the condition:<pre>"image/jpg,image/png,image/gif"</pre><br />The following value would not pass the condition:<pre>["image/jpg,text/plain"]</pre>Data elements other than `Content-Type` are treated as strings, regardless of the presence of commas. |
| Matching Any Content | To configure the POST policy to allow any content within a form field, use `starts-with` with an empty value (""). This example allows any value for `success_action_redirect`:<pre>["starts-with", "$success_action_redirect", ""]</pre> |
| Specifying Ranges | For form fields that accept a range, separate the upper and lower limit with a comma. This example allows a file size from 1 to 10 MiB:<pre>["content-length-range", 1048576, 10485760]</pre> |

The specific conditions supported in a POST policy are described in [Conditions](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-HTTPPOSTConstructPolicy.html#sigv4-PolicyConditions).

### Conditions

Each form field that you specify in a form (except `x-amz-signature`, `file`, `policy`, and field names that have an `x-ignore-` prefix) must appear in the list of conditions.

> [!NOTE]
> All variables within the form are expanded prior to validating the POST policy. Therefore, all condition matching should be against the expanded form fields. Suppose that you want to restrict your object key name to a specific prefix (`user/user1`). In this case, you set the key form field to `user/user1/${filename}`. Your POST policy should be `[ "starts-with", "$key", "user/user1/" ]` (do not enter `[ "starts-with", "$key", "user/user1/${filename}" ]`). For more information, see [Condition Matching](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-HTTPPOSTConstructPolicy.html#sigv4-ConditionMatching).

Policy document conditions are described in the following table.

| Element Name | Description |
| --- | --- |
| acl | Specifies the ACL value that must be used in the form submission. <br />This condition supports exact matching and `starts-with` condition match type discussed in the following section. |
| bucket | Specifies the acceptable bucket name. <br />This condition supports exact matching condition match type. |
| content-length-range | The minimum and maximum allowable size for the uploaded content. <br />This condition supports `content-length-range` condition match type. |
| Cache-Control`Content-Type`<br />`Content-Disposition`<br />`Content-Encoding`<br />`Expires` | REST-specific headers. For more information, see [POST Object](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTObjectPOST.html).<br />This condition supports exact matching and `starts-with` condition match type. |
| key | The acceptable key name or a prefix of the uploaded object.<br />This condition supports exact matching and `starts-with` condition match type. |
| success\_action\_redirect`redirect` | The URL to which the client is redirected upon successful upload.<br />This condition supports exact matching and `starts-with` condition match type. |
| success\_action\_status | The status code returned to the client upon successful upload if `success_action_redirect` is not specified.<br />This condition supports exact matching. |
| x-amz-algorithm | The signing algorithm that must be used during signature calculation. For AWS Signature Version 4, the value is `AWS4-HMAC-SHA256`. <br />This condition supports exact matching. |
| x-amz-credential | The credentials that you used to calculate the signature. It provides access key ID and scope information identifying region and service for which the signature is valid. This should be the same scope you used in calculating the signing key for signature calculation. <br />It is a string of the following form:<br />`{{<your-access-key-id>}}/{{<date>}}/{{<aws-region>}}/{{<aws-service>}}/aws4_request`<br />For example:<br />` AKIAIOSFODNN7EXAMPLE/20130728/us-east-1/s3/aws4_request`<br />For Amazon S3, the aws-service string is `s3`. For a list of Amazon S3 `aws-region` strings, see [Regions and Endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html#s3_region) in the *AWS General Reference*. This is required if a POST policy document is included with the request.<br />This condition supports exact matching. |
| x-amz-date | The date value specified in the ISO8601 formatted string. For example, `20130728T000000Z`. The date must be same that you used in creating the signing key for signature calculation.<br />This is required if a POST policy document is included with the request.<br />This condition supports exact matching. |
| x-amz-security-token | Amazon DevPay security token. <br />Each request that uses Amazon DevPay requires two `x-amz-security-token` form fields: one for the product token and one for the user token. As a result, the values must be separated by commas. For example, if the user token is `eW91dHViZQ==` and the product token is `b0hnNVNKWVJIQTA=`, you set the POST policy entry to: `{ "x-amz-security-token": "eW91dHViZQ==,b0hnNVNKWVJIQTA=" }`.<br />For more information about Amazon DevPay, see [Using DevPay](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingDevPay.html) in the *Amazon Simple Storage Service User Guide*. |
| x-amz-meta-\* | User-specified metadata. <br />This condition supports exact matching and `starts-with` condition match type.  |
| x-amz-\* | See POST Object ([POST Object](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTObjectPOST.html) for other `x-amz-*` headers. <br />This condition supports exact matching. |

> [!NOTE]
> If your toolkit adds more form fields (for example, Flash adds `filename`), you must add them to the POST policy document. If you can control this functionality, prefix `x-ignore-` to the field so Amazon S3 ignores the feature and it won't affect future versions of this feature.

### Character Escaping

Characters that must be escaped within a POST policy document are described in the following table.

|  Escape Sequence  |  Description  |
| --- | --- |
| \\\\ | Backslash |
| \\b | Backspace |
| \\f | Form feed |
| \\n | New line |
| \\r | Carriage return |
| \\t | Horizontal tab |
| \\u{{xxxx}} | All Unicode characters |

Now that you are acquainted with forms and policies, and understand how signing works, you can try a POST upload example. You need to write the code to calculate the signature. The example provides a sample form, and a POST policy that you can use to test your signature calculations. For more information, see [Example: Browser-Based Upload using HTTP POST (Using AWS Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-post-example.html).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-HTTPPOSTConstructPolicy.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-HTTPPOSTConstructPolicy.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15)
- Adapted (not in the official docs): the Markdown twin of the page that the snippet is taken from puts display line numbers (`1.`, `2.`, ...) at the start of every line of 1 code block; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- The "Topics" link list of the source was omitted as a pure link list.
- The examples intentionally make the uploaded object publicly readable (`public-read` ACL), so anyone can read it; in production keep the object private and grant access with narrower permissions.
- The access key ID in the examples is the AWS documentation placeholder `AKIAIOSFODNN7EXAMPLE` and the signature values are example values, not real credentials.
- Omitted: the example POST policy document and the sentence that introduces it, because its last condition ends with a trailing comma (`["starts-with", "$key", "user/eric/"],` before `]`), so it is not valid JSON; the source gives no corrected form.
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-post-example.html (retrieved 2026-12-02): the POST policy of the related page "Example: Browser-based upload using HTTP POST (using AWS Signature Version 4)" is shown in place of the omitted example.
- Corrected from the official docs: the source says "midnight"; https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-post-example.html (retrieved 2026-12-02) describes the expiration `2015-12-30T12:00:00.000Z` as "before noon UTC on December 30, 2015", so `T12:00:00.000Z` is noon.
- Omitted: the `\$` (Dollar symbol) and `\v` (Vertical tab) rows of the character escaping table, because the POST policy is a JSON document and RFC 8259 section 7 (https://www.rfc-editor.org/rfc/rfc8259#section-7, retrieved 2026-12-10) defines no `\$` or `\v` escape in a JSON string.
- Omitted: the opening paragraph of "Conditions" and its list ("Request must specify the `johnsmith` bucket name." and so on), because the list describes the conditions of the omitted example policy, not the policy shown on this page.

## Related

- [s3-developer](./README.md)
- [Browser-Based Uploads Using POST (AWS Signature Version 4)](./sigv4-usinghttppost.md)
- [Creating HTML Forms](./sigv4-httppostforms.md)
- [POST Upload Example](./sigv4-post-example.md)
- [Authenticating Requests: Browser-Based Uploads Using POST (AWS Signature Version 4)](./sigv4-authentication-httppost.md)
