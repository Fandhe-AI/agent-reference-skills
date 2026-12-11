---
source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/HTTPPOSTForms.html
---

# HTML forms (AWS signature version 2)

## Signature / Usage

When you communicate with Amazon S3, you normally use the REST API to perform put, get, delete, and other operations. With POST, users upload data directly to Amazon S3 through their browsers, which cannot create a REST `PUT` request.

To allow users to upload content to Amazon S3 by using their browsers, you use HTML forms. HTML forms consist of a form declaration and form fields. The form declaration contains high-level information about the request. The form fields contain detailed information about the request, as well as the policy that is used to authenticate it and ensure that it meets the conditions that you specify.

> [!NOTE]
> The form data and boundaries (excluding the contents of the file) cannot exceed 20 KB.

This section explains how to use HTML forms.

### HTML form encoding

The form and policy must be UTF-8 encoded. You can apply UTF-8 encoding to the form by specifying it in the HTML heading or as a request header.

> [!NOTE]
> The HTML form declaration does not accept query string authentication parameters.

The following is an example of UTF-8 encoding in the HTML heading:

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```xml
<html>
  <head>
    ...
    <meta http-equiv="Content-Type" content="text/html; charset=UTF-8" />
    ...
  </head>
  <body>
```

The following is an example of UTF-8 encoding in a request header:

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```http
Content-Type: text/html; charset=UTF-8
```

### HTML form declaration

The form declaration has three components: the action, the method, and the enclosure type. If any of these values is improperly set, the request fails.

The action specifies the URL that processes the request, which must be set to the URL of the bucket. For example, if the name of your bucket is `awsexamplebucket1` and the Region is US West (N. California), the URL is `https://awsexamplebucket1.s3.us-west-1.amazonaws.com/`.

> [!NOTE]
> The key name is specified in a form field.

The method must be POST.

The enclosure type (enctype) must be specified and must be set to multipart/form-data for both file uploads and text area uploads. For more information, go to [RFC 1867](http://www.ietf.org/rfc/rfc1867.txt).

**Example**
The following example is a form declaration for the bucket "awsexamplebucket1".

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```xml
<form action="https://awsexamplebucket1.s3.us-west-1.amazonaws.com/" method="post"

enctype="multipart/form-data">
```

### HTML form fields

The following table describes fields that can be used within an HTML form.

> [!NOTE]
> The variable `${filename}` is automatically replaced with the name of the file provided by the user and is recognized by all form fields. If the browser or client provides a full or partial path to the file, only the text following the last slash (/) or backslash (\\) will be used. For example, "C:\\Program Files\\directory1\\file.txt" will be interpreted as "file.txt". If no file or file name is provided, the variable is replaced with an empty string.

| Field name | Description | Required |
| --- | --- | --- |
| AWSAccessKeyId | The AWS Access Key ID of the owner of the bucket who grants an anonymous user access for a request that satisfies the set of constraints in the policy. This field is required if the request includes a policy document. | Conditional |
| acl | An Amazon S3 access control list (ACL). If an invalid access control list is specified, an error is generated.<br />Type: String<br />Default: private<br /> Valid Values: `private \| public-read \| public-read-write \| aws-exec-read \| authenticated-read \| bucket-owner-read \| bucket-owner-full-control `  | No |
| Cache-Control, Content-Type, Content-Disposition, Content-Encoding, Expires | REST-specific headers. For more information, see [PUT Object](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTObjectPUT.html). | No |
| key | The name of the uploaded key.<br />To use the filename provided by the user, use the ${filename} variable. For example, if user Betty uploads the file lolcatz.jpg and you specify /user/betty/${filename}, the file is stored as /user/betty/lolcatz.jpg.<br />For more information, see [Working with object metadata](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingMetadata.html). | Yes |
| policy | Security policy describing what is permitted in the request. Requests without a security policy are considered anonymous and will succeed only on publicly writable buckets.  | No |
| success\_action\_redirect, redirect | The URL to which the client is redirected upon successful upload. Amazon S3 appends the bucket, key, and etag values as query string parameters to the URL.<br />If success\_action\_redirect is not specified, Amazon S3 returns the empty document type specified in the success\_action\_status field.<br />If Amazon S3 cannot interpret the URL, it ignores the field.<br />If the upload fails, Amazon S3 displays an error and does not redirect the user to a URL.<br />For more information, see [Redirection](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/HTTPPOSTForms.html#HTTPPOSTConstructingPolicyRedirection).   The redirect field name is deprecated and support for the redirect field name will be removed in the future.   | No |
| success\_action\_status | The status code returned to the client upon successful upload if success\_action\_redirect is not specified.<br />Valid values are 200, 201, or 204 (default).<br />If the value is set to 200 or 204, Amazon S3 returns an empty document with a 200 or 204 status code.<br />If the value is set to 201, Amazon S3 returns an XML document with a 201 status code. For information about the content of the XML document, see [POST Object](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTObjectPOST.html).<br />If the value is not set or if it is set to an invalid value, Amazon S3 returns an empty document with a 204 status code.  Some versions of the Adobe Flash player do not properly handle HTTP responses with an empty body. To support uploads through Adobe Flash, we recommend setting `success_action_status` to 201.  | No |
| signature | The HMAC signature constructed by using the secret access key that corresponds to the provided AWSAccessKeyId. This field is required if a policy document is included with the request. <br />For more information, see [Identity and Access Management for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-iam.html). | Conditional |
| x-amz-security-token | A security token used by session credentials<br /> If the request is using Amazon DevPay then it requires two `x-amz-security-token` form fields: one for the product token and one for the user token.<br />If the request is using session credentials, then it requires one `x-amz-security-token` form. For more information, see [Temporary Security Credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp.html) in the *IAM User Guide*.<br /> | No |
| Other field names prefixed with x-amz-meta- | User-specified metadata. <br />Amazon S3 does not validate or use this data.<br />For more information, see [PUT Object](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTObjectPUT.html). | No |
| file | File or text content. <br />The file or content must be the last field in the form. Any fields below it are ignored.<br />You cannot upload more than one file at a time. | Yes |

### Policy construction

The policy is a UTF-8 and Base64-encoded JSON document that specifies conditions that the request must meet and is used to authenticate the content. Depending on how you design your policy documents, you can use them per upload, per user, for all uploads, or according to other designs that meet your needs.

> [!NOTE]
> Although the policy document is optional, we highly recommend it over making a bucket publicly writable.

The policy document contains the expiration and conditions.

#### Expiration

The expiration element specifies the expiration date of the policy in ISO 8601 UTC date format. For example, "2007-12-01T12:00:00.000Z" specifies that the policy is not valid after noon UTC on 2007-12-01. Expiration is required in a policy.

#### Conditions

The conditions in the policy document validate the contents of the uploaded object. Each form field that you specify in the form (except AWSAccessKeyId, signature, file, policy, and field names that have an x-ignore- prefix) must be included in the list of conditions.

> [!NOTE]
> If you have multiple fields with the same name, the values must be separated by commas. For example, if you have two fields named "x-amz-meta-tag" and the first one has a value of "Ninja" and second has a value of "Stallman", you would set the policy document to `Ninja,Stallman`.
> All variables within the form are expanded before the policy is validated. Therefore, all condition matching should be performed against the expanded fields. For example, if you set the key field to `user/betty/${filename}`, your policy might be `[ "starts-with", "$key", "user/betty/" ]`. Do not enter `[ "starts-with", "$key", "user/betty/${filename}" ]`. For more information, see [Condition matching](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/HTTPPOSTForms.html#ConditionMatching).

The following table describes policy document conditions.

| Element name | Description |
| --- | --- |
| acl | Specifies conditions that the ACL must meet. <br />Supports exact matching and `starts-with`.  |
| content-length-range | Specifies the minimum and maximum allowable size for the uploaded content. <br />Supports range matching. |
| Cache-Control, Content-Type, Content-Disposition, Content-Encoding, Expires | REST-specific headers. <br />Supports exact matching and `starts-with`. |
| key | The name of the uploaded key.<br />Supports exact matching and `starts-with`.  |
| success\_action\_redirect, redirect  | The URL to which the client is redirected upon successful upload.<br />Supports exact matching and `starts-with`.  |
| success\_action\_status | The status code returned to the client upon successful upload if success\_action\_redirect is not specified.<br />Supports exact matching.  |
| x-amz-security-token | Amazon DevPay security token. <br />Each request that uses Amazon DevPay requires two `x-amz-security-token` form fields: one for the product token and one for the user token. As a result, the values must be separated by commas. For example, if the user token is `eW91dHViZQ==` and the product token is `b0hnNVNKWVJIQTA=`, you set the policy entry to: `{ "x-amz-security-token": "eW91dHViZQ==,b0hnNVNKWVJIQTA=" }`. |
| Other field names prefixed with x-amz-meta- | User-specified metadata. <br />Supports exact matching and `starts-with`.  |

> [!NOTE]
> If your toolkit adds additional fields (e.g., Flash adds filename), you must add them to the policy document. If you can control this functionality, prefix `x-ignore-` to the field so Amazon S3 ignores the feature and it won't affect future versions of this feature.

#### Condition matching

The following table describes condition matching types. Although you must specify one condition for each form field that you specify in the form, you can create more complex matching criteria by specifying multiple conditions for a form field.

|  Condition  |  Description  |
| --- | --- |
| Exact Matches | Exact matches verify that fields match specific values. This example indicates that the ACL must be set to public-read:<pre>{"acl": "public-read" }</pre><br />This example is an alternate way to indicate that the ACL must be set to public-read:<pre>[ "eq", "$acl", "public-read" ]</pre> |
| Starts With | If the value must start with a certain value, use starts-with. This example indicates that the key must start with user/betty:<pre>["starts-with", "$key", "user/betty/"]</pre> |
| Matching Any Content | To configure the policy to allow any content within a field, use starts-with with an empty value. This example allows any success\_action\_redirect:<pre>["starts-with", "$success_action_redirect", ""]</pre> |
| Specifying Ranges | For fields that accept ranges, separate the upper and lower ranges with a comma. This example allows a file size from 1 to 10 megabytes:<pre>["content-length-range", 1048579, 10485760]</pre> |

#### Character escaping

The following table describes characters that must be escaped within a policy document.

|  Escape sequence  |  Description  |
| --- | --- |
| \\\\ | Backslash |
| \\b | Backspace |
| \\f | Form feed |
| \\n | New line |
| \\r | Carriage return |
| \\t | Horizontal tab |
| \\u{{xxxx}} | All Unicode characters |

### Constructing a signature

| Step | Description |
| --- | --- |
| 1 | Encode the policy by using UTF-8. |
| 2 | Encode those UTF-8 bytes by using Base64. |
| 3 | Sign the policy with your secret access key by using HMAC SHA-1. |
| 4 | Encode the SHA-1 signature by using Base64. |

For general information about authentication, see [Identity and Access Management for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-iam.html).

### Redirection

This section describes how to handle redirects.

#### General redirection

On completion of the POST request, the user is redirected to the location that you specified in the `success_action_redirect` field. If Amazon S3 cannot interpret the URL, it ignores the `success_action_redirect` field.

If `success_action_redirect` is not specified, Amazon S3 returns the empty document type specified in the `success_action_status` field.

If the POST request fails, Amazon S3 displays an error and does not provide a redirect.

#### Pre-upload redirection

If your bucket was created using <CreateBucketConfiguration>, your end users might require a redirect. If this occurs, some browsers might handle the redirect incorrectly. This is relatively rare but is most likely to occur right after a bucket is created.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/HTTPPOSTForms.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/HTTPPOSTForms.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15)
- Adapted (not in the official docs): the Markdown twin of the source puts display line numbers (`1.`, `2.`, ...) at the start of every line of 3 code blocks; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- The "Topics" link list of the source was omitted as a pure link list.
- Signature Version 2 is being turned off (deprecated) in Amazon S3 and new implementations should use Signature Version 4; https://docs.aws.amazon.com/AmazonS3/latest/developerguide/specify-signature-version.html (retrieved 2026-12-02) states that "Signature Version 2 is being turned off (deprecated) in Amazon S3." This page documents the Signature Version 2 protocol as the source does.
- The examples intentionally make the uploaded object publicly readable (`public-read` ACL), so anyone can read it; in production keep the object private and grant access with narrower permissions.
- Omitted: the example policy document and the sentence that introduces it, because its last condition ends with a trailing comma (`["starts-with", "$key", "user/eric/"],` before `]`), so it is not valid JSON; the source gives no corrected form.
- Corrected from the official docs: the source says "midnight"; https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-post-example.html (retrieved 2026-12-02) describes the expiration `2015-12-30T12:00:00.000Z` as "before noon UTC on December 30, 2015", so `T12:00:00.000Z` is noon.
- Omitted: the `\$` (Dollar sign) and `\v` (Vertical tab) rows of the character escaping table, because the policy is a JSON document and RFC 8259 section 7 (https://www.rfc-editor.org/rfc/rfc8259#section-7, retrieved 2026-12-10) defines no `\$` or `\v` escape in a JSON string.

## Related

- [s3-developer](./README.md)
- [Browser-based uploads using POST (AWS signature version 2)](./usinghttppost.md)
- [Upload examples (AWS signature version 2)](./httppostexamples.md)
- [POST with adobe flash (AWS signature version 2)](./httppostflash.md)
