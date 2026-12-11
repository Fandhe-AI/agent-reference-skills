---
source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTAPI.html
---

# Making requests using the REST API

## Signature / Usage

This section contains information on how to make requests to Amazon S3 endpoints by using the REST API. For a list of Amazon S3 endpoints, see [Regions and Endpoints](https://docs.aws.amazon.com/general/latest/gr/s3.html) in the *AWS General Reference*.

### Constructing S3 hostnames for REST API requests

Amazon S3 endpoints follow the structure shown below:

```
s3.{{Region}}.amazonaws.com
```

Amazon S3 access points endpoints and dual-stack endpoints also follow the standard structure:
- **Amazon S3 access points** ‐`s3-accesspoint.{{Region}}.amazonaws.com`
- **Dual-stack** ‐ `s3.dualstack.{{Region}}.amazonaws.com` 

For a complete list of Amazon S3 Regions and endpoints, see [Amazon S3 endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/s3.html) in the *Amazon Web Services General Reference*.

### Virtual hosted‐style and path‐style requests

When making requests by using the REST API, you can use virtual hosted–style or path-style URIs for the Amazon S3 endpoints. For more information, see [Path-style requests](https://docs.aws.amazon.com/AmazonS3/latest/userguide/VirtualHosting.html#path-style-access).

**Example Virtual hosted–Style request**  
Following is an example of a virtual hosted–style request to delete the `puppy.jpg` file from the bucket named `examplebucket` in the US West (Oregon) Region. For more information about virtual hosted-style requests, see [Path-style requests](https://docs.aws.amazon.com/AmazonS3/latest/userguide/VirtualHosting.html#virtual-hosted-style-access).   

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed; `x-amz-date` was changed from an HTTP-date to ISO 8601 basic format (`20160411T120000Z`), as `x-amz-date` requires; the block is otherwise unchanged.

```http
DELETE /puppy.jpg HTTP/1.1
Host: examplebucket.s3.us-west-2.amazonaws.com
Date: Mon, 11 Apr 2016 12:00:00 GMT
x-amz-date: 20160411T120000Z
Authorization: {{authorization string}}
```

**Example Path-style request**  
Following is an example of a path-style version of the same request.  

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed; `x-amz-date` was changed from an HTTP-date to ISO 8601 basic format (`20160411T120000Z`), as `x-amz-date` requires; the block is otherwise unchanged.

```http
DELETE /examplebucket/puppy.jpg HTTP/1.1
Host: s3.us-west-2.amazonaws.com
Date: Mon, 11 Apr 2016 12:00:00 GMT
x-amz-date: 20160411T120000Z
Authorization: {{authorization string}}
```
Currently, Amazon S3 supports both virtual-hosted-style and path-style URL access in all AWS Regions.  
For more information about path-style requests, see [Path-style requests](https://docs.aws.amazon.com/AmazonS3/latest/userguide/VirtualHosting.html#path-style-access).  
Update (September 23, 2020) – To make sure that customers have the time that they need to transition to virtual-hosted–style URLs, we have decided to delay the deprecation of path-style URLs. For more information, see [Amazon S3 Path Deprecation Plan – The Rest of the Story](https://aws.amazon.com/blogs/aws/amazon-s3-path-deprecation-plan-the-rest-of-the-story/) in the *AWS News Blog*.

### Making requests to dual-stack endpoints by using the REST API

When using the REST API, you can directly access a dual-stack endpoint by using a virtual hosted–style or a path style endpoint name (URI). All Amazon S3 dual-stack endpoint names include the region in the name. Unlike the standard IPv4-only endpoints, both virtual hosted–style and a path-style endpoints use region-specific endpoint names. 

**Example Virtual hosted–Style dual-stack endpoint request**  
You can use a virtual hosted–style endpoint in your REST request as shown in the following example that retrieves the `puppy.jpg` object from the bucket named `examplebucket` in the US West (Oregon) Region.   

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed; `x-amz-date` was changed from an HTTP-date to ISO 8601 basic format (`20160411T120000Z`), as `x-amz-date` requires; the block is otherwise unchanged.

```http
GET /puppy.jpg HTTP/1.1
Host: examplebucket.s3.dualstack.us-west-2.amazonaws.com
Date: Mon, 11 Apr 2016 12:00:00 GMT
x-amz-date: 20160411T120000Z
Authorization: {{authorization string}}
```

**Example Path-style dual-stack endpoint request**  
Or you can use a path-style endpoint in your request as shown in the following example.   

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed; `x-amz-date` was changed from an HTTP-date to ISO 8601 basic format (`20160411T120000Z`), as `x-amz-date` requires; the block is otherwise unchanged.

```http
GET /examplebucket/puppy.jpg HTTP/1.1
Host: s3.dualstack.us-west-2.amazonaws.com
Date: Mon, 11 Apr 2016 12:00:00 GMT
x-amz-date: 20160411T120000Z
Authorization: {{authorization string}}
```

For more information about dual-stack endpoints, see [Using Amazon S3 dual-stack endpoints](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/dual-stack-endpoints.html). 

For more information about making requests using the REST API, see the following topics.

**Topics**
- [Constructing S3 hostnames for REST API requests](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTAPI.html#constructing-hostname-rest-api-requests)
- [Virtual hosted‐style and path‐style requests](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTAPI.html#virtual-hosted-path-style-requests)
- [Making requests to dual-stack endpoints by using the REST API](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTAPI.html#rest-api-dual-stack)
- [Request redirection and the REST API](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTRedirect.html)
- [Request routing](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/UsingRouting.html)

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTAPI.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTAPI.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15)
- Adapted (not in the official docs): the Markdown twin of the source puts display line numbers (`1.`, `2.`, ...) at the start of every line of 4 code blocks; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- The requests use the placeholder `{{authorization string}}` for the `Authorization` header value; no real signature is shown.
- Dual-stack endpoints are described in more detail on the dual-stack endpoints page of this category.
- Adapted (not in the official docs): the `x-amz-date` header value in the examples was changed from `Mon, 11 Apr 2016 12:00:00 GMT` to `20160411T120000Z`; `x-amz-date` must be in ISO 8601 basic format (see `restcommonresponseheaders.md`).

## Related

- [s3-developer](./README.md)
- [Making requests](./makingrequests.md)
- [Using Amazon S3 dual-stack endpoints](./dual-stack-endpoints.md)
- [Request redirection and the REST API](./restredirect.md)
- [Request routing](./usingrouting.md)
