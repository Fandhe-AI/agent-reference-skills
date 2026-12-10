# s3-developer

| Name | Description | Path |
| --- | --- | --- |
| What is Amazon S3? | Amazon Simple Storage Service (Amazon S3) is an object storage service that offers industry-leading scalability, data availability, security, and performance. | [welcome.md](./welcome.md) |
| Common response headers | The following table describes response headers that are common to most Amazon S3 responses. | [restcommonresponseheaders.md](./restcommonresponseheaders.md) |
| Making requests | Amazon S3 is a REST service. | [makingrequests.md](./makingrequests.md) |
| Making requests to Amazon S3 over IPv6 | Amazon Simple Storage Service (Amazon S3) supports the ability to access S3 buckets using the Internet Protocol version 6 (IPv6), in addition to the IPv4 protocol. | [ipv6-access.md](./ipv6-access.md) |
| Using Amazon S3 dual-stack endpoints | Explains how to make requests to Amazon S3 dual-stack endpoints. | [dual-stack-endpoints.md](./dual-stack-endpoints.md) |
| Making requests using AWS account or IAM user credentials | Make requests using your AWS account or IAM user credentials to access your AWS resources. | [authusingacctorusercredentials.md](./authusingacctorusercredentials.md) |
| Making requests using IAM user temporary credentials | Make requests using your IAM user temporary security credentials to access your AWS resources using the AWS SDK for Java. | [authusingtempsessiontoken.md](./authusingtempsessiontoken.md) |
| Making requests using federated user temporary credentials | Make requests using your temporary security credentials to access your AWS resources. | [authusingtempfederationtoken.md](./authusingtempfederationtoken.md) |
| Making requests using the REST API | This section contains information on how to make requests to Amazon S3 endpoints by using the REST API. | [restapi.md](./restapi.md) |
| Request redirection and the REST API | Process HTTP redirects by using the Amazon S3 REST API. | [restredirect.md](./restredirect.md) |
| Request routing | Describes routing requests and DNS issues to consider when designing your service or application. | [usingrouting.md](./usingrouting.md) |
| Developing with Amazon S3 using the AWS SDKs | AWS software development kits (SDKs) are available for many popular programming languages. | [sdk-general-information-section.md](./sdk-general-information-section.md) |
| Specifying the Signature Version in request authentication | Amazon S3 supports only AWS Signature Version 4 in most AWS Regions. | [specify-signature-version.md](./specify-signature-version.md) |
| Getting Amazon S3 request IDs for AWS Support | Get Amazon S3 request IDs for contacting Support. | [get-request-ids.md](./get-request-ids.md) |
| Supported Amazon S3 object-level API operations for S3 Tables | Learn about supported object-level API operations for S3 Tables | [developing-s3-tables-apis.md](./developing-s3-tables-apis.md) |
| Authenticating Requests (AWS Signature Version 4) | Every interaction with Amazon S3 is either authenticated or anonymous. | [sig-v4-authenticating-requests.md](./sig-v4-authenticating-requests.md) |
| Authenticating Requests: Using the Authorization Header (AWS Signature Version 4) | Using the HTTP `Authorization` header is the most common method of providing authentication information. | [sigv4-auth-using-authorization-header.md](./sigv4-auth-using-authorization-header.md) |
| Signature Calculations for the Authorization Header: Transferring Payload in a Single Chunk (AWS Signature Version 4) | Authenticate requests using the HTTP authorization header to compute a checksum for smaller payloads. | [sig-v4-header-based-auth.md](./sig-v4-header-based-auth.md) |
| Signature Calculations for the Authorization Header: Transferring Payload in Multiple Chunks (Chunked Upload) (AWS Signature Version 4) | Perform a chunked upload to authenticate requests using the HTTP authorization header. | [sigv4-streaming.md](./sigv4-streaming.md) |
| Signature calculations for trailing headers (chunked uploads) (AWS Signature Version 4) | Perform a chunked upload that includes trailing headers to authenticate requests using the HTTP authorization header. | [sigv4-streaming-trailers.md](./sigv4-streaming-trailers.md) |
| Authenticating Requests: Using Query Parameters (AWS Signature Version 4) | Authenticate requests using the query parameters to express a request entirely in a URL. | [sigv4-query-string-auth.md](./sigv4-query-string-auth.md) |
| Examples: Signature Calculations in AWS Signature Version 4 | Provides code samples of signature calculations written in Java and C# in AWS Signature Version 4. | [sig-v4-examples-using-sdks.md](./sig-v4-examples-using-sdks.md) |
| Authenticating Requests: Browser-Based Uploads Using POST (AWS Signature Version 4) | How to authenticate AWS Signature Version 4 HTTPPOST requests for Amazon S3. | [sigv4-authentication-httppost.md](./sigv4-authentication-httppost.md) |
| Amazon S3 Signature Version 4 Authentication Specific Policy Keys | How to use AWS Signature Version 4 authentication specific policy keys. | [bucket-policy-s3-sigv4-conditions.md](./bucket-policy-s3-sigv4-conditions.md) |
| Browser-Based Uploads Using POST (AWS Signature Version 4) | This section discusses how to upload files directly to Amazon S3 through a browser using HTTP POST requests. | [sigv4-usinghttppost.md](./sigv4-usinghttppost.md) |
| POST Object | The `POST` operation adds an object to a specified bucket by using HTML forms. | [restobjectpost.md](./restobjectpost.md) |
