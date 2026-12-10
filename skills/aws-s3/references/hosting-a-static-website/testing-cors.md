---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/testing-cors.html
---

# Testing CORS

## Signature / Usage

To test your CORS configuration, a CORS preflight request can be sent with the `OPTIONS` method so that the server can respond if it is acceptable to send the request. When Amazon S3 receives a preflight request, S3 evaluates the CORS configuration for the bucket and uses the first `CORSRule` rule that matches the incoming request to enable a cross-origin request. For a rule to match, the following conditions must be met:
- The `Origin` header in a CORS request to your bucket must match the origins in the `AllowedOrigins` element in your CORS configuration.
- The HTTP methods that are specified in the `Access-Control-Request-Method` in a CORS request to your bucket must match the method or methods listed in the `AllowedMethods` element in your CORS configuration.
- The headers listed in the `Access-Control-Request-Headers` header in a preflight request must match the headers in the `AllowedHeaders` element in your CORS configuration.

The following is an example of a CORS configuration. To create a CORS Configuration, see [Configuring CORS](https://docs.aws.amazon.com/AmazonS3/latest/userguide/enabling-cors-examples.html). For more examples of a CORS configuration, see [Elements of a CORS configuration](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ManageCorsUsing.html).

For guidance on configuring and troubleshooting CORS rules, see [How do I configure CORS in Amazon S3 and confirm the CORS rules using cURL?](https://repost.aws/knowledge-center/s3-configure-cors) in the AWS re:Post Knowledge Center.

*JSON*

```JSON
[
    {
        "AllowedHeaders": [
            "Authorization"
        ],
        "AllowedMethods": [
            "GET",
            "PUT",
            "POST",
            "DELETE"
        ],
        "AllowedOrigins": [
            "http://www.example1.com"
        ],
        "ExposeHeaders":  [
             "x-amz-meta-custom-header"
        ]

    }
]
```

To test the CORS configuration, you can send a preflight `OPTIONS` check by using the following CURL command. CURL is a command-line tool that can be used to interact with S3. For more information, see [CURL](https://curl.se/).

Adapted (not in the official docs): the `-H "Access-Control-Expose-Headers: x-amz-meta-custom-header"` request header line is removed because `Access-Control-Expose-Headers` is a response header.

```
 curl -v -X OPTIONS \
  -H "Origin: http://www.example1.com" \
  -H "Access-Control-Request-Method: PUT" \
  -H "Access-Control-Request-Headers: Authorization" \
     "http://bucket_name.s3.amazonaws.com/object_prefix_name"
```

In the above example, the `curl -v -X OPTIONS` command is used to send a preflight request to S3 to inquire if it is allowed by S3 to send a `PUT` request on an object from the cross origin `http://www.example1.com`. The header `Access-Control-Request-Headers` is optional.
- In response to the `Access-Control-Request-Method` header in the preflight `OPTIONS` request, Amazon S3 returns the list of allowed methods if the requested methods match.
- In response to the `Access-Control-Request-Headers` header in the preflight `OPTIONS` request, Amazon S3 returns the list of allowed headers if the requested headers match.

> [!NOTE]
> When sending a preflight request, if any of the CORS request headers are not allowed, none of the response CORS headers are returned.

In response to this preflight `OPTIONS` request, you will receive a `200 OK` response. For common error codes received when testing CORS and more information to solve CORS related issues, see [Troubleshooting CORS](https://docs.aws.amazon.com/AmazonS3/latest/userguide/cors-troubleshooting.html).

```
< HTTP/1.1 200 OK
< Date: Fri, 12 Jul 2024 00:23:51 GMT
< Access-Control-Allow-Origin: http://www.example1.com
< Access-Control-Allow-Methods: GET, PUT, POST, DELETE
< Access-Control-Allow-Headers: Authorization
< Access-Control-Expose-Headers: x-amz-meta-custom-header
< Access-Control-Allow-Credentials: true
< Vary: Origin, Access-Control-Request-Headers, Access-Control-Request-Method
< Server: AmazonS3
< Content-Length: 0
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/testing-cors.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/testing-cors.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the line `-H "Access-Control-Expose-Headers: x-amz-meta-custom-header"\` is removed from the curl command, because https://docs.aws.amazon.com/AmazonS3/latest/API/RESTOPTIONSobject.html (retrieved 2026-12-02) lists `Origin`, `Access-Control-Request-Method`, and `Access-Control-Request-Headers` as the request headers of a preflight `OPTIONS` request and lists `Access-Control-Expose-Headers` only as a response header.
- Corrected from the official docs: the source says "`curl -v -x OPTIONS` command is used to send a preflight request to S3 to inquire if it is allowed by S3 to send a `PUT` request on an object from the cross origin `http://www.example1.com`. The headers `Access-Control-Request-Headers` and `Access-Control-Expose-Headers` are optional."; the curl command in the same page shows `curl -v -X OPTIONS`, and https://docs.aws.amazon.com/AmazonS3/latest/API/RESTOPTIONSobject.html (retrieved 2026-12-02) shows `Access-Control-Request-Headers` as a request header that is not required and `Access-Control-Expose-Headers` as a response header ("The header `Access-Control-Request-Headers` is optional.").
- Omitted: the list item "In response to the `Access-Control-Expose-Headers` header in the preflight `OPTIONS` request, ...", because https://docs.aws.amazon.com/AmazonS3/latest/API/RESTOPTIONSobject.html (retrieved 2026-12-02) lists `Access-Control-Expose-Headers` only as a response header, not as a request header of the preflight request.
- Note: the `curl` command is a documentation example that sends a preflight `OPTIONS` request; replace `bucket_name` and `object_prefix_name` with your own values.

## Related

- [hosting-a-static-website](./README.md)
- [Website endpoints](./websiteendpoints.md)
- [Enabling website hosting](./enablewebsitehosting.md)
- [Configuring an index document](./indexdocumentsupport.md)
- [Configuring a custom error document](./customerrordocsupport.md)
- [Setting permissions for website access](./websiteaccesspermissionsreqd.md)
- [(Optional) Logging web traffic](./loggingwebsitetraffic.md)
- [(Optional) Configuring a webpage redirect](./how-to-page-redirect.md)
- [Using cross-origin resource sharing (CORS)](./cors.md)
- [Elements of a CORS configuration](./managecorsusing.md)
- [Configuring cross-origin resource sharing (CORS)](./enabling-cors-examples.md)
- [Troubleshooting CORS](./cors-troubleshooting.md)
- [Tutorial: Configuring a static website on Amazon S3](./hostingwebsiteons3setup.md)
- [Speeding up your website with Amazon CloudFront](./website-hosting-cloudfront-walkthrough.md)
- [Cleaning up your example resources](./getting-started-cleanup.md)
- [Deploying a static website to AWS Amplify Hosting from an S3 general purpose bucket](./website-hosting-amplify.md)
