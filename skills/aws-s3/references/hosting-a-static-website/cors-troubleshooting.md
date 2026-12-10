---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/cors-troubleshooting.html
---

# Troubleshooting CORS

## Signature / Usage

The following topics can help you troubleshoot some common CORS issues related to S3.

### 403 Forbidden error: CORS is not enabled for this bucket

The following `403 Forbidden` error occurs when a cross-origin request is sent to Amazon S3 but CORS is not configured on your S3 bucket.

 Error: `HTTP/1.1 403 Forbidden CORS Response: CORS is not enabled for this bucket. `

The CORS configuration is a document or policy with rules that identify the origins that you will allow to access your bucket, the operations (HTTP methods) that you will support for each origin, and other operation-specific information. See how to [configure CORS](https://docs.aws.amazon.com/AmazonS3/latest/userguide/enabling-cors-examples.html) on S3 by using the Amazon S3 console, AWS SDKs, and REST API. For more information on CORS and examples of a CORS configuration, see [Elements of CORS](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ManageCorsUsing.html#cors-example-1).

### 403 Forbidden error: This CORS request is not allowed

The following `403 Forbidden` error is received when a CORS rule in your CORS configuration doesn't match the data in your request.

Error: ` HTTP/1.1 403 Forbidden CORS Response: This CORS request is not allowed.`

As a result, this `403 Forbidden` error can occur for multiple reasons:
- Origin is not allowed.
- Methods are not allowed.
- Requested headers are not allowed.

For each request that Amazon S3 receives, you must have a CORS rule in your CORS configuration that matches the data in your request.

#### Origin is not allowed

 The `Origin` header in a CORS request to your bucket must match the origins in the `AllowedOrigins` element in your CORS configuration. A wildcard character (`"*"`) in the `AllowedOrigins` element would match all origins. For more information on how to update the `AllowedOrigins` element, see [Configuring cross-origin resource sharing (CORS)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/enabling-cors-examples.html).

 For example, if only the `http://www.example1.com` domain is included in the `AllowedOrigins` element, then a CORS request sent from the `http://www.example2.com` domain would receive the `403 Forbidden` error.

The following example shows part of a CORS configuration that includes the `http://www.example1.com` domain in the `AllowedOrigins` element.

```
"AllowedOrigins":[
   "http://www.example1.com"
]
```

For a CORS request sent from the `http://www.example2.com` domain to be successful, the `http://www.example2.com` domain should be included in the `AllowedOrigins` element of CORS configuration.

Adapted (not in the official docs): a comma is added between the two array elements, as JSON requires.

```
"AllowedOrigins":[
   "http://www.example1.com",
   "http://www.example2.com"
]
```

#### Methods are not allowed

 The HTTP methods that are specified in the `Access-Control-Request-Method` in a CORS request to your bucket must match the method or methods listed in the `AllowedMethods` element in your CORS configuration. The `AllowedMethods` element does not accept a wildcard character; list each method that you allow. For more information on how to update the `AllowedOrigins` element, see [Configuring cross-origin resource sharing (CORS)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/enabling-cors-examples.html).

In a CORS configuration, you can specify the following methods in the `AllowedMethods` element:
- `GET`
- `PUT`
- `POST`
- `DELETE`
- `HEAD`

The following example shows part of a CORS configuration that includes the `GET` method in the `AllowedMethods` element. Only requests including the `GET` method would succeed.

```
"AllowedMethods":[
   "GET"
]
```

 If an HTTP method (for example, `PUT`) was used in a CORS request or included in a pre-flight CORS request to your bucket but the method isn't present in your CORS configuration, the request would result in a `403 Forbidden` error. To allow this CORS request or CORS pre-flight request, the `PUT` method must be added to your CORS configuration.

Adapted (not in the official docs): a comma is added between the two array elements, as JSON requires.

```
"AllowedMethods":[
   "GET",
   "PUT"
]
```

#### Requested headers are not allowed

 The headers listed in the `Access-Control-Request-Headers` header in a pre-flight request must match the headers in the `AllowedHeaders` element in your CORS configuration. For a list of common headers that can be used in requests to Amazon S3, see [Common Request Headers](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTCommonRequestHeaders.html). For more information on how to update the `AllowedHeaders` element, see [Configuring cross-origin resource sharing (CORS)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/enabling-cors-examples.html).

The following example shows part of a CORS configuration that includes the `Authorization` header in the `AllowedHeaders` element. Only requests for the `Authorization` header would succeed.

```
"AllowedHeaders":  [
    "Authorization"
]
```

 If a header (for example `Content-MD5` was included in a CORS request but the header isn't present in your CORS configuration, the request would result in a `403 Forbidden` error. To allow this CORS request , the `Content-MD5` header must be added to your CORS configuration. If you want to pass both `Authorization` and `Content-MD5` headers in a CORS request to your bucket, confirm that both headers are included in the `AllowedHeaders` element in your CORS configuration.

Adapted (not in the official docs): a comma is added between the two array elements, as JSON requires.

```
"AllowedHeaders":  [
    "Authorization",
    "Content-MD5"
]
```

### Headers not found in CORS response

 The `ExposeHeaders` element in your CORS configuration identifies which response headers that you would like to make accessible to scripts and applications running in browsers, in response to a CORS request.

If your objects stored in your S3 bucket have user-defined metadata (for example, `x-amz-meta-custom-header`) along with the response data, this custom header could contain additional metadata or information that you want to access from your client-side JavaScript code. However, by default, browsers block access to custom headers for security reasons. To allow your client-side JavaScript to access custom headers, you need to include the header in your CORS configuration.

 In the example below, the `x-amz-meta-custom-header1` header is included in the `ExposeHeaders` element. The `x-amz-meta-custom-header2` isn't included in the `ExposeHeaders` element and is missing from the CORS configuration. Scripts running in the browser can read only the response headers that are included in the `ExposeHeaders` element, such as `x-amz-meta-custom-header1`; the request still returns a `200 OK`.

```
"ExposeHeaders":  [
    "x-amz-meta-custom-header1"
]
```

 To ensure scripts running in the browser can read all headers, add all permitted headers to the `ExposeHeaders` element in your CORS configuration as shown below.

```
"ExposeHeaders":  [
    "x-amz-meta-custom-header1",
    "x-amz-meta-custom-header2"
]
```

### Considerations of CORS on S3 proxy integrations

If you are experiencing errors and have already checked the CORS configuration on your S3 bucket, and the cross-origin request is sent to proxies such as AWS CloudFront, try the following:
- Configure the settings to allow the `OPTIONS` method for HTTP requests.
- Configure the proxy to forward the following headers: `Origin`, `Access-Control-Request-Headers`, and `Access-Control-Request-Method`.
- Configure the proxy settings to include the origin header in its cache key. This is important because caching proxies that don't include the origin header in their cache key may serve cached responses that don't include the appropriate CORS headers for different origins.

Some proxies provide pre-defined features for CORS requests. For example, in CloudFront, you can configure a policy that includes the headers

 that enable cross-origin resource sharing (CORS) requests when the origin is an Amazon S3 bucket.

 This policy has the following settings:
- Headers included in origin requests:

   `Origin`

   `Access-Control-Request-Headers`

   `Access-Control-Request-Method`
- Cookies included in origin requests: None
- Query strings included in origin requests: None

For more information, see [Control origin requests with a policy](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/controlling-origin-requests.htm) and [Use managed origin request policies](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-managed-origin-request-policies.html#managed-origin-request-policy-cors-s3) in the *CloudFront Developer Guide*.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/cors-troubleshooting.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/cors-troubleshooting.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source says "element would match all HTTP methods"; in the `AllowedOrigins` paragraph, https://docs.aws.amazon.com/AmazonS3/latest/userguide/ManageCorsUsing.html (`*` as the origin enables all the origins; retrieved 2026-12-10) shows that the wildcard matches all origins.
- Corrected from the official docs: the source says "A wildcard character (`"*"`) in `AllowedMethods` would match all HTTP methods."; https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3/service/2006-03-01/s3-2006-03-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30, `CORSRule.AllowedMethods`; retrieved 2026-12-10) shows that valid values are `GET`, `PUT`, `HEAD`, `POST`, and `DELETE` only.
- Corrected from the official docs: the source says "In the response, only the values included in the `ExposeHeaders` element would be returned. If the request included the `x-amz-meta-custom-header2` header in the `Access-Control-Expose-Headers` header, the response would still return a `200 OK`. However, only the permitted header, For example `x-amz-meta-custom-header` would be returned and show in the response."; https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3/service/2006-03-01/s3-2006-03-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30, `CORSRule.ExposeHeaders`; retrieved 2026-12-10) shows that `ExposeHeaders` lists the response headers that applications can access; `Access-Control-Expose-Headers` is a response header, not a request header.
- Corrected from the official docs: the source says "To ensure all headers appear in the response"; the same `CORSRule.ExposeHeaders` definition (retrieved 2026-12-10) shows that the element controls which response headers applications can access.
- Adapted (not in the official docs): the source writes the two-element `AllowedOrigins`, `AllowedMethods` and `AllowedHeaders` arrays in the "after" examples without a comma between the elements, which is not valid JSON; a comma is added in each.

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
- [Testing CORS](./testing-cors.md)
- [Tutorial: Configuring a static website on Amazon S3](./hostingwebsiteons3setup.md)
- [Speeding up your website with Amazon CloudFront](./website-hosting-cloudfront-walkthrough.md)
- [Cleaning up your example resources](./getting-started-cleanup.md)
- [Deploying a static website to AWS Amplify Hosting from an S3 general purpose bucket](./website-hosting-amplify.md)
