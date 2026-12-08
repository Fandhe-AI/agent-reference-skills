---
source: https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/edge-functions-choosing.html
---

# Differences between CloudFront Functions and Lambda@Edge

## Signature / Usage

CloudFront Functions and Lambda@Edge both provide a way to run code in response to CloudFront events. 

CloudFront Functions is ideal for lightweight, short-running functions for the following use cases:
- **Cache key normalization** – Transform HTTP request attributes (headers, query strings, cookies, and even the URL path) to create an optimal [cache key](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/understanding-the-cache-key.html), which can improve your cache hit ratio.
- **Header manipulation** – Insert, modify, or delete HTTP headers in the request or response. For example, you can add a `True-Client-IP` header to every request.
- **URL redirects or rewrites** – Redirect viewers to other pages based on information in the request, or rewrite all requests from one path to another.
- **Request authorization** – Validate hashed authorization tokens, such as JSON web tokens (JWT), by inspecting authorization headers or other request metadata.

To get started with CloudFront Functions, see [Customize at the edge with CloudFront Functions](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-functions.html).

Lambda@Edge is ideal for the following use cases:
- Functions that take several milliseconds or more to complete
- Functions that require adjustable CPU or memory
- Functions that depend on third-party libraries (including the AWS SDK, for integration with other AWS services)
- Functions that need more than one network call per invocation
- Functions that require file system access or access to the body of HTTP requests

To get started with Lambda@Edge, see [Customize at the edge with Lambda@Edge](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/lambda-at-the-edge.html).

To help you choose the option for your use case, use the following table to understand the differences between CloudFront Functions and Lambda@Edge. For information about differences that apply for origin modification helper methods, see [Choose between CloudFront Functions and Lambda@Edge](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/helper-functions-origin-modification.html#origin-modification-considerations).

|  | CloudFront Functions | Lambda@Edge | 
| --- | --- | --- | 
| Programming languages | JavaScript (ECMAScript 5.1 compliant) | Node.js and Python | 
| Event sources |  +  Viewer request <br />+  Viewer response   |  +  Viewer request <br />+  Viewer response <br />+  Origin request <br />+  Origin response   | 
| Supports [Amazon CloudFront KeyValueStore](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/kvs-with-functions.html) | Yes<br />CloudFront KeyValueStore only supports [JavaScript runtime 2.0](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/functions-javascript-runtime-20.html) | No | 
| Scale | Up to millions of requests per second | Up to 10,000 requests per second per Region | 
| Function duration | Submillisecond | Up to 30 seconds (viewer request and viewer response)<br />Up to 30 seconds (origin request and origin response) | 
| Maximum function memory size | 2 MB | 128 MB (viewer request and viewer response)<br />10,240 MB (10 GB) (origin request and origin response)<br />For more information, see [Quotas on Lambda@Edge](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cloudfront-limits.html#limits-lambda-at-edge). | 
| Maximum size of the function code and included libraries | 10 KB | 50 MB (viewer request and viewer response)<br />50 MB (origin request and origin response) | 
| Network access | Yes, one call per invocation to an origin configured on the same distribution | Yes, any destination | 
| File system access | No | Yes | 
| Access to the request body | No | Yes | 
| Access to geolocation and device data | Yes | No (viewer request and viewer response)<br />Yes (origin request and origin response) | 
| Can build and test entirely within CloudFront | Yes | No | 
| Function logging and metrics | Yes | Yes | 

Snippet taken from https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/lambda-edge-how-it-works-tutorial.html

```javascript
'use strict';
export const handler = (event, context, callback) => {

    //Get contents of response
    const response = event.Records[0].cf.response;
    const headers = response.headers;

    //Set new headers
    headers['strict-transport-security'] = [{key: 'Strict-Transport-Security', value: 'max-age=63072000; includeSubdomains; preload'}];
    headers['content-security-policy'] = [{key: 'Content-Security-Policy', value: "default-src 'none'; img-src 'self'; script-src 'self'; style-src 'self'; object-src 'none'"}];
    headers['x-content-type-options'] = [{key: 'X-Content-Type-Options', value: 'nosniff'}];
    headers['x-frame-options'] = [{key: 'X-Frame-Options', value: 'DENY'}];
    headers['x-xss-protection'] = [{key: 'X-XSS-Protection', value: '1; mode=block'}];
    headers['referrer-policy'] = [{key: 'Referrer-Policy', value: 'same-origin'}];

    //Return modified response
    callback(null, response);
};
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/edge-functions-choosing.html (Markdown twin https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/edge-functions-choosing.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-19)
- Snippet taken from https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/lambda-edge-how-it-works-tutorial.html (retrieved 2026-12-02): the source page has no code; the page compares CloudFront Functions with Lambda@Edge, and this is the Lambda@Edge viewer/origin response function of the tutorial (it adds security headers to a response).
- Distance: this is AWS CloudFront and Lambda@Edge. Other edge or serverless runtimes are covered by other skills, for example `cloudflare-workers` (Cloudflare Workers), `vercel` (Vercel Functions and Edge) and `gcp-run` (Google Cloud Run functions); their APIs are different and are not mixed here.

## Related

- [lambda-edge](./README.md)
- [lambda-at-the-edge](./lambda-at-the-edge.md)
- [lambda-edge-how-it-works-tutorial](./lambda-edge-how-it-works-tutorial.md)
