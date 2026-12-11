---
source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-HTTPPOSTForms.html
---

# Creating an HTML Form (Using AWS Signature Version 4)

## Signature / Usage

To allow users to upload content to Amazon S3 by using their browsers (HTTP POST requests), you use HTML forms. HTML forms consist of a form declaration and form fields. The form declaration contains high-level information about the request. The form fields contain detailed request information.

This section describes how to create HTML forms. For a working example of browser-based upload using HTTP POST and related signature calculations for request authentication, see [Example: Browser-Based Upload using HTTP POST (Using AWS Signature Version 4)](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-post-example.html).

The form and policy must be UTF-8 encoded. You can apply UTF-8 encoding to the form by specifying `charset=UTF-8` in the `content` attribute. The following is an example of UTF-8 encoding in the HTML heading.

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

Following is an example of UTF-8 encoding in a request header.

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```http
Content-Type: text/html; charset=UTF-8
```

> [!NOTE]
> The form data and boundaries (excluding the contents of the file) cannot exceed 20KB.

### HTML Form Declaration

The HTML form declaration has the following three attributes:

- `action` – The URL that processes the request, which must be set to the URL of the bucket. For example, if the name of your bucket is `examplebucket`, the URL is `https://examplebucket.s3.amazonaws.com/`.
  > [!NOTE]
  > The key name is specified in a form field.
- `method` – The method must be POST.
- `enctype` – The enclosure type (`enctype`) must be set to multipart/form-data for both file uploads and text area uploads. For more information about `enctype`, see [RFC 1867](http://www.ietf.org/rfc/rfc1867.txt).

This is a form declaration for the bucket `examplebucket`.

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed; the form `action` uses `https://` instead of `http://`.

```xml
<form action="https://examplebucket.s3.amazonaws.com/" method="post"

enctype="multipart/form-data">
```

### HTML Form Fields

The following table describes a list of fields that you can use within a form. Among other fields, there is a signature field that you can use to authenticate requests. There are fields for you to specify the signature calculation algorithm (`x-amz-algorithm`), the credential scope (`x-amz-credential`) that you used to generate the signing key, and the date (`x-amz-date`) used to calculate the signature. Amazon S3 uses this information to re-create the signature. If the signatures match, Amazon S3 processes the request.

> [!NOTE]
> The variable `${filename}` is automatically replaced with the name of the file provided by the user and is recognized by all form fields. If the browser or client provides a full or partial path to the file, only the text following the last slash (/) or backslash (\\) is used (for example, `C:\Program Files\directory1\file.txt` is interpreted as `file.txt`). If no file or file name is provided, the variable is replaced with an empty string.

If you don't provide elements required for authenticated requests, such as the `policy` element, the request is assumed to be anonymous and will succeed only if you have configured the bucket for public read and write.

| Element Name | Description | Required |
| --- | --- | --- |
| acl | An Amazon S3 access control list (ACL). If an invalid ACL is specified, Amazon S3 denies the request. For more information about ACLs, see [Using Amazon S3 ACLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3_ACLs_UsingACLs.html).<br />Type: String<br />Default: private<br /> Valid Values: `private \| public-read \| public-read-write \| aws-exec-read \| authenticated-read \| bucket-owner-read \| bucket-owner-full-control `  | No |
| Cache-Control`Content-Type`<br />`Content-Disposition`<br />`Content-Encoding`<br />`Expires` | REST-specific headers. For more information, see [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html). | No |
| key | The key name of the uploaded object.<br />To use the file name provided by the user, use the ${filename} variable. For example, if you upload a file `photo1.jpg` and you specify `/user/user1/${filename}` as key name, the file is stored as `/user/user1/photo1.jpg`.<br />For more information, see [Object Key and Metadata](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingMetadata.html) in the *Amazon Simple Storage Service User Guide*. | Yes |
| policy | The base64-encoded security policy that describes what is permitted in the request. For authenticated requests, a policy is required. <br />Requests without a security policy are considered anonymous and will succeed only on a publicly writable bucket.  | Required for authenticated requests |
| success\_action\_redirect | The URL to which the client is redirected upon successful upload.<br />If `success_action_redirect` is not specified, or Amazon S3 cannot interpret the URL, Amazon S3 returns the empty document type that is specified in the `success_action_status` field.<br />If the upload fails, Amazon S3 returns an error and does not redirect the user to another URL.<br /> | No |
| success\_action\_status | The status code returned to the client upon successful upload if `success_action_redirect` is not specified.<br />Valid values are `200`, `201`, or `204` (default).<br />If the value is set to 200 or 204, Amazon S3 returns an empty document with the specified status code.<br />If the value is set to 201, Amazon S3 returns an XML document with a 201 status code. For information about the content of the XML document, see [POST Object](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTObjectPOST.html).<br />If the value is not set or is invalid, Amazon S3 returns an empty document with a 204 status code.  Some versions of the Adobe Flash player do not properly handle HTTP responses with an empty body. To support uploads through Adobe Flash, we recommend setting `success_action_status` to 201.  | No |
| x-amz-algorithm | The signing algorithm used to authenticate the request. For AWS Signature Version 4, the value is `AWS4-HMAC-SHA256`.<br /> This field is required if a policy document is included with the request. | Required for authenticated requests |
| x-amz-credential |  In addition to your access key ID, this field also provides scope information identifying region and service for which the signature is valid. This should be the same scope you used in calculating the signing key for signature calculation. <br />It is a string of the following form:<br />`{{<your-access-key-id>}}/{{<date>}}/{{<aws-region>}}/{{<aws-service>}}/aws4_request `<br />For example:<br /> ` AKIAIOSFODNN7EXAMPLE/20130728/us-east-1/s3/aws4_request` ` `<br />  For Amazon S3, the aws-service string is s3. For a list of Amazon S3 aws-region strings, see [Regions and Endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html#s3_region) in the AWS General Reference. This is required if a policy document is included with the request. | Required for authenticated requests |
| x-amz-date | It is the date value in ISO8601 format. For example, `20130728T000000Z`. <br />It is the same date you used in creating the signing key (for example, 20130728). This must also be the same value you provide in the policy (`x-amz-date`) that you signed. <br />This is required if a policy document is included with the request. | Required for authenticated requests |
| x-amz-security-token | A security token used by Amazon DevPay and session credentials<br /> If the request is using Amazon DevPay, it requires two `x-amz-security-token` form fields: one for the product token and one for the user token. For more information, see [Using DevPay](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingDevPay.html) in the *Amazon Simple Storage Service User Guide*.<br />If the request is using session credentials, it requires one `x-amz-security-token` form. For more information, see [Requesting Temporary Security Credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html) in the *IAM User Guide*. | No |
| x-amz-signature | (AWS Signature Version 4) The HMAC-SHA256 hash of the security policy. <br /> This field is required if a policy document is included with the request. | Required for authenticated requests |
| x-amz-meta-\* | Field names starting with this prefix are user-defined metadata. Each one is stored and returned as a set of key-value pairs. Amazon S3 doesn't validate or interpret user-defined metadata. For more information, see [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html). | No |
| x-amz-\* | See POST Object ([POST Object](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTObjectPOST.html) for other `x-amz-*` headers. | No |
| file | File or text content. <br />The file or content must be the last field in the form.<br />You cannot upload more than one file at a time. | Yes |

Conditional items are required for authenticated requests and are optional for anonymous requests.

Now that you know how to create forms, next you can create a security policy that you can sign. For more information, see [POST Policy](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-HTTPPOSTConstructPolicy.html).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-HTTPPOSTForms.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/sigv4-HTTPPOSTForms.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15)
- Adapted (not in the official docs): the Markdown twin of the source puts display line numbers (`1.`, `2.`, ...) at the start of every line of 3 code blocks; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- The "Topics" link list of the source was omitted as a pure link list.
- The `acl` form field in the source (including the `public-read` value) makes the uploaded object publicly readable, so anyone can read it; in production keep the object private and grant access with narrower permissions.
- Adapted (not in the official docs): the source says "http://examplebucket.s3.amazonaws.com/"; changed to `https://` in the `action` description and the form declaration so that the upload and its signed form fields are not sent in clear text.

## Related

- [s3-developer](./README.md)
- [Browser-Based Uploads Using POST (AWS Signature Version 4)](./sigv4-usinghttppost.md)
- [POST Policy](./sigv4-httppostconstructpolicy.md)
- [POST Upload Example](./sigv4-post-example.md)
- [POST Object](./restobjectpost.md)
