---
source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/HTTPPOSTFlash.html
---

# POST with adobe flash (AWS signature version 2)

## Signature / Usage

This section describes how to use `POST` with Adobe Flash.

### Adobe flash player security

By default, the Adobe Flash Player security model prohibits Adobe Flash Players from making network connections to servers outside the domain that serves the SWF file.

To override the default, you must upload a publicly readable crossdomain.xml file to the bucket that will accept POST uploads. The following is a sample crossdomain.xml file.

```xml
1. <?xml version="1.0"?>
2. <!DOCTYPE cross-domain-policy SYSTEM
3. "http://www.macromedia.com/xml/dtds/cross-domain-policy.dtd">
4. <cross-domain-policy>
5. <allow-access-from domain="*" secure="false" />
6. </cross-domain-policy>
```

> [!NOTE]
> For more information about the Adobe Flash security model, go to the Adobe website.
> Adding the crossdomain.xml file to your bucket allows any Adobe Flash Player to connect to the crossdomain.xml file within your bucket; however, it does not grant access to the actual Amazon S3 bucket.

### Adobe flash considerations

 The FileReference API in Adobe Flash adds the `Filename` form field to the POST request. When you build Adobe Flash applications that upload to Amazon S3 by using the FileReference API action, include the following condition in your policy:

```json
1. ['starts-with', '$Filename', '']
```

Some versions of the Adobe Flash Player do not properly handle HTTP responses that have an empty body. To configure POST to return a response that does not have an empty body, set `success_action_status` to 201. Amazon S3 will then return an XML document with a 201 status code. For information about the content of the XML document, see [POST Object](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTObjectPOST.html). For information about form fields, see [HTML form fields](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/HTTPPOSTForms.html#HTTPPOSTFormFields).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/HTTPPOSTFlash.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/HTTPPOSTFlash.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15)
- Signature Version 2 is being turned off (deprecated) in Amazon S3 and new implementations should use Signature Version 4; https://docs.aws.amazon.com/AmazonS3/latest/developerguide/specify-signature-version.html (retrieved 2026-12-02) states that "Signature Version 2 is being turned off (deprecated) in Amazon S3." This page documents the Signature Version 2 protocol as the source does.
- The sample `crossdomain.xml` intentionally allows access from any domain (`domain="*"`) with `secure="false"` and is publicly readable; in production restrict `domain` to the origins you trust and require HTTPS (`secure="true"`).

## Related

- [s3-developer](./README.md)
- [Browser-based uploads using POST (AWS signature version 2)](./usinghttppost.md)
- [HTML forms (AWS signature version 2)](./httppostforms.md)
