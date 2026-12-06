---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-optimizing-performance.html
---

# Optimizing S3 Express One Zone performance

## Signature / Usage

Amazon S3 Express One Zone is a high-performance storage class that delivers consistent single-digit millisecond data access for latency-sensitive applications. S3 Express One Zone stores your data in a directory bucket located in a single Availability Zone that you select when you create the bucket. You can co-locate your storage with compute resources in the same Availability Zone to reduce data access latency. S3 Express One Zone supports request-intensive workloads such as machine learning training, analytics, high-performance computing, and media processing. For more information, see [Working with directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html).

Individual directories automatically scale to higher request rates without requiring you to gradually increase traffic or distribute requests across randomized prefixes. Your application must still use enough concurrent requests and network capacity to reach high aggregate throughput. The following guidelines explain how to design your directory hierarchy and configure your compute, network, and clients for the best S3 Express One Zone performance.

### Design your directory hierarchy for performance

Directory buckets organize objects in a hierarchical namespace. The forward slash (`/`) is the only supported delimiter, and each forward slash in an object key defines a directory boundary. For example, uploading an object with the key `documents/reports/quarterly.txt` creates the `documents/` and `documents/reports/` directories if they don't already exist. Empty directories are removed automatically when their last object or subdirectory is deleted.

This behavior differs from general purpose buckets, which use a flat namespace and treat prefixes as strings within object keys. Directory buckets don't return object keys in lexicographical order. Applications that depend on lexicographically sorted `ListObjectsV2` results must change that behavior before using a directory bucket.

#### Create dense directories

For the best performance, design your object keys so that related objects reuse the same directories and each directory contains many entries. Entries can be objects or subdirectories. Dense directories reduce the number of directories that S3 must create or remove for operations such as `PutObject`, `DeleteObject`, `CreateMultipartUpload`, and `AbortMultipartUpload`. They also reduce the number of directories that `ListObjectsV2` must traverse to return a page of results.

Avoid key structures that create many sparse directories. Directory buckets distribute load automatically, so you don't need to add entropy to object key prefixes. Adding entropy can create sparse intermediate directories and reduce the opportunity to reuse existing directories. Choose directory boundaries that correspond to groupings your application needs when listing objects, and avoid hierarchy levels that your application never uses.

For example, the following key pattern creates a different parent directory for every object:

```
s3://my-bucket/0cc175b9/job-1/file1
s3://my-bucket/92eb5ffe/job-1/file2
s3://my-bucket/4a8a08f0/job-1/file3
```

Each `job-1/` directory is separate because it has a different parent. If your application doesn't need the hash for another purpose, remove it and store the objects in one reusable directory:

```
s3://my-bucket/job-1/file1
s3://my-bucket/job-1/file2
s3://my-bucket/job-1/file3
```

This structure lets uploads reuse `job-1/` and gives list requests fewer directories to traverse.

#### Use a delimiter for meaningful groupings

Use `/` when your application needs to group objects into directories during `ListObjectsV2` operations. Use another character when you need a separator in an object key but don't need a directory boundary.

For example, a `YYYY/MM/DD/HH/` key structure creates a directory for every year, month, day, and hour. If your application lists objects by month but never by day or hour, use `/` for the year and month boundaries and another separator for the remaining components:

```
s3://my-bucket/2024/04/12-01-file1
s3://my-bucket/2024/04/12-02-file2
s3://my-bucket/2024/04/13-01-file3
```

This pattern preserves the `2024/04/` grouping while avoiding unnecessary day and hour directories.

#### Use delimited list requests when possible

A `ListObjectsV2` request without a delimiter traverses the hierarchy recursively. A request with a delimiter returns the objects and subdirectories in the directory identified by the `prefix` parameter. Use delimited requests when your application can list one level of the hierarchy at a time. This approach reduces the number of directories traversed for each request and can lower request latency. The following request lists the immediate contents of the `2024/` directory:

```bash
aws s3api list-objects-v2 \
    --bucket amzn-s3-demo-bucket--usw2-az1--x-s3 \
    --prefix '2024/' \
    --delimiter '/'
```

The response returns subdirectories such as `2024/04/`, `2024/05/`, and `2024/06/` in `CommonPrefixes`. Your application can then issue separate delimited requests for the subdirectories it needs. Directory bucket list results are unsorted, including when you use a delimiter, so your application must not depend on lexicographical result order.

### Co-locate storage and compute resources

Create your directory bucket in the same Availability Zone as your compute resources. This co-location shortens the network path between your application and storage, which reduces data access latency. Applications can access a directory bucket from other Availability Zones, but cross-AZ requests can experience some higher latency.

### Use a gateway VPC endpoint

Configure the gateway VPC endpoint for S3 Express One Zone directory buckets when applications in a VPC access directory buckets. S3 Express One Zone uses a different gateway VPC endpoint than general purpose Amazon S3, so you must create the endpoint for directory buckets rather than the general purpose Amazon S3 gateway endpoint. A gateway endpoint provides a direct path from your VPC to your directory buckets without requiring an internet gateway or network address translation device. This configuration can reduce the time that packets spend on the network and removes the cost and throughput constraints of a NAT device from the request path. For endpoint requirements and configuration instructions, see [Networking for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-networking.html).

### Use the AWS SDKs or AWS CLI for session-based authentication

Use the latest AWS SDKs or AWS CLI to manage session-based authentication for Zonal endpoint API operations on directory buckets. The SDKs and CLI automatically call `CreateSession`, cache the temporary security credentials, sign requests with those credentials, and obtain new credentials before the five-minute session expires. You don't need to create or refresh session tokens in your application.

Grant `s3express:CreateSession` permission for the directory bucket in a bucket policy or an IAM identity-based policy. `CreateSession` uses the caller's IAM credentials to establish temporary credentials that are scoped to the directory bucket and support fast authentication and authorization. For more information, see [Authorizing Zonal endpoint API operations with `CreateSession`](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-create-session.html).

### Use the latest AWS SDK and a CRT-based S3 client

Use the latest version of the AWS SDK so that your application receives current support for directory buckets, retry behavior, connection management, and S3 performance improvements. The AWS Common Runtime (CRT) libraries provide optimized networking, connection management, and S3 transfer capabilities. The CRT-based S3 client can improve throughput by using concurrent connections, multipart uploads, and byte-range requests where appropriate.

The CRT is available through all AWS SDKs except Go and Rust. Availability and configuration differ by SDK. For current support and configuration information, see [AWS Common Runtime (CRT) libraries](https://docs.aws.amazon.com/sdkref/latest/guide/common-runtime.html).

For Java 2.x applications, consider using [S3 Transfer Manager](https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/transfer-manager.html). Transfer Manager uses the CRT-based S3 client to parallelize transfers and manage multipart upload and byte-range download operations.

### Use concurrent requests for high throughput

A single connection has a fixed limit on the number of bytes it can transfer per second. Issue multiple concurrent requests when your workload needs more throughput than one connection can provide. Concurrency can also reduce the end-to-end transfer time for large objects by uploading multipart parts or downloading byte ranges in parallel.

Tune concurrency by measuring the network, CPU, memory, and application-processing capacity of your compute environment. Increase concurrency until the application reaches the required throughput or another resource becomes the bottleneck. Choose EC2 instance types with enough network bandwidth, CPU, and memory for the request rate and transfer throughput that your workload requires.

For large object downloads, use concurrent byte-range requests when your client supports them. For multipart objects, align byte-range requests with the original part boundaries when possible. Use multipart upload for large object uploads so that the client can send parts concurrently and retry an individual part instead of restarting the complete transfer.

### Use CRC32 or CRC32C for the best performance

Directory buckets support CRC32, CRC32C, SHA-1, and SHA-256 checksums for validating data during upload and download. S3 Express One Zone doesn't support MD5-based checksums. CRC32 is the default checksum used by AWS SDKs for directory bucket transfers. Use CRC32 or CRC32C when you want the best checksum performance.

### Configure timeouts and retries for your workload

AWS SDKs automatically retry retryable S3 errors and use backoff between attempts. Start with the SDK's standard retry behavior, and then tune timeout and retry settings based on your application's latency requirements and observed request distribution. Avoid retrying every slow request at the same time because synchronized retries can increase load and delay recovery.

For latency-sensitive applications, measure request latency by operation and object size. If a request exceeds the latency your application can tolerate, issue a retry using a new connection. Monitor retry rates and HTTP `5xx` responses so that you can distinguish isolated slow requests from exhausted client resources, insufficient network capacity, or a request rate that exceeds the directory bucket quota.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-optimizing-performance.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-optimizing-performance.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

## Related

- [working-with-directory-buckets](./README.md)
- [High performance workloads](./directory-bucket-high-performance.md)
