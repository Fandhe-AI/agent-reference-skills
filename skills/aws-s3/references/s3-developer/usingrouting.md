---
source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/UsingRouting.html
---

# Request routing

## Signature / Usage

Programs that make requests against buckets created using the [CreateBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html) API that include a [CreateBucketConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucketConfiguration.html) must support redirects. Additionally, some clients that do not respect DNS TTLs might encounter issues.

This section describes routing and DNS issues to consider when designing your service or application for use with Amazon S3.

### Request redirection and the REST API

Amazon S3 uses the Domain Name System (DNS) to route requests to facilities that can process them. This system works effectively, but temporary routing errors can occur. If a request arrives at the wrong Amazon S3 location, Amazon S3 responds with a temporary redirect that tells the requester to resend the request to a new endpoint. If a request is incorrectly formed, Amazon S3 uses permanent redirects to provide direction on how to perform the request correctly.

> [!IMPORTANT]
> To use this feature, you must have an application that can handle Amazon S3 redirect responses. The only exception is for applications that work exclusively with buckets that were created without `<CreateBucketConfiguration>`. For more information about location constraints, see [Accessing and listing an Amazon S3 bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-bucket-intro.html).
> For all Regions that launched after March 20, 2019, if a request arrives at the wrong Amazon S3 location, Amazon S3 returns an HTTP 400 Bad Request error.
> For more information about enabling or disabling an AWS Region, see [AWS Regions and Endpoints](https://docs.aws.amazon.com/general/latest/gr/rande.html) in the *AWS General Reference*.

#### DNS routing

DNS routing routes requests to appropriate Amazon S3 facilities. The following figure and procedure show an example of DNS routing.

**DNS routing request steps**

1. The client makes a DNS request to get an object stored on Amazon S3.

1. The client receives one or more IP addresses for facilities that can process the request. In this example, the IP address is for Facility B.

1. The client makes a request to Amazon S3 Facility B.

1. Facility B returns a copy of the object to the client.

#### Temporary request redirection

A temporary redirect is a type of error response that signals to the requester that they should resend the request to a different endpoint. Due to the distributed nature of Amazon S3, requests can be temporarily routed to the wrong facility. This is most likely to occur immediately after buckets are created or deleted.

For example, if you create a new bucket and immediately make a request to the bucket, you might receive a temporary redirect, depending on the location constraint of the bucket. If you created the bucket in the US East (N. Virginia) AWS Region, you will not see the redirect because this is also the default Amazon S3 endpoint.

However, if the bucket is created in any other Region, any requests for the bucket go to the default endpoint while the bucket's DNS entry is propagated. The default endpoint redirects the request to the correct endpoint with an HTTP 302 response. Temporary redirects contain a URI to the correct facility, which you can use to immediately resend the request.

> [!IMPORTANT]
> Don't reuse an endpoint provided by a previous redirect response. It might appear to work (even for long periods of time), but it might provide unpredictable results and will eventually fail without notice.

The following figure and procedure shows an example of a temporary redirect.

**Temporary request redirection steps**

1. The client makes a DNS request to get an object stored on Amazon S3.

1. The client receives one or more IP addresses for facilities that can process the request.

1. The client makes a request to Amazon S3 Facility B.

1. Facility B returns a redirect indicating the object is available from Location C.

1. The client resends the request to Facility C.

1. Facility C returns a copy of the object.

#### Request redirection examples

The following are examples of temporary request redirection responses.

##### REST API temporary redirect response

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```http
HTTP/1.1 307 Temporary Redirect
Location: http://awsexamplebucket1.s3-gztb4pa9sq.amazonaws.com/photos/puppy.jpg?rk=e2c69a31
Content-Type: application/xml
Transfer-Encoding: chunked
Date: Fri, 12 Oct 2007 01:12:56 GMT
Server: AmazonS3

<?xml version="1.0" encoding="UTF-8"?>
<Error>
  <Code>TemporaryRedirect</Code>
  <Message>Please re-send this request to the specified temporary endpoint.
  Continue to use the original request endpoint for future requests.</Message>
  <Endpoint>awsexamplebucket1.s3-gztb4pa9sq.amazonaws.com</Endpoint>
</Error>
```

### DNS considerations

 One of the design requirements of Amazon S3 is extremely high availability. One of the ways we meet this requirement is by updating the IP addresses associated with the Amazon S3 endpoint in DNS as needed. These changes are automatically reflected in short-lived clients, but not in some long-lived clients. Long-lived clients will need to take special action to re-resolve the Amazon S3 endpoint periodically to benefit from these changes. For more information about virtual machines (VMs), refer to the following: 
- For Java, Sun's JVM caches DNS lookups forever by default; go to the "InetAddress Caching" section of [the InetAddress documentation](https://docs.oracle.com/javase/9/docs/api/java/net/InetAddress.html) for information on how to change this behavior. 
- For PHP, the persistent PHP VM that runs in the most popular deployment configurations caches DNS lookups until the VM is restarted. Go to [the getHostByName PHP docs.](http://us2.php.net/manual/en/function.gethostbyname.php) 

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/UsingRouting.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/UsingRouting.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15)
- Adapted (not in the official docs): the Markdown twin of the source puts display line numbers (`1.`, `2.`, ...) at the start of every line of 1 code block; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- The two figures referenced by "The following figure and procedure ..." (DNS routing and temporary request redirection) are not reproduced; the numbered steps that follow each sentence are kept.
- The DNS considerations list names Java and PHP behavior in prose only; the page has no Java or PHP code.
- Omitted: the "Permanent request redirection" section, because its example says that path-style requests to a bucket created with `<CreateBucketConfiguration>` are permanently redirected; https://docs.aws.amazon.com/AmazonS3/latest/userguide/VirtualHosting.html (retrieved 2026-12-02) states "Currently, Amazon S3 supports both virtual-hosted-style and path-style URL access in all AWS Regions."

## Related

- [s3-developer](./README.md)
- [Request redirection and the REST API](./restredirect.md)
- [Making requests using the REST API](./restapi.md)
- [Making requests](./makingrequests.md)
