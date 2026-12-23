---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-server-logs.html
---

# Logging requests with server access logging for S3 Vectors

## Signature / Usage

Server access logging records the requests that are made to a vector bucket and to the vector indexes in it. Each log record describes one request, including the requester, the vector bucket, the vector index (for index-level operations), the operation, the response status, and the error code if the request failed. S3 Vectors delivers the log records as space-delimited log files to an Amazon S3 general purpose bucket that you choose, called the *destination bucket*. You turn on server access logging for each vector bucket, and it applies to every vector index in that vector bucket.

S3 Vectors delivers server access log records on a best-effort basis. Most log records are delivered within a few hours of the time that they are recorded. A log record might be delivered long after the request was processed, it might be duplicated, or it might not be delivered at all. Server access logging isn't meant to be a complete accounting of all requests. For a record of S3 Vectors API calls in your AWS account, use CloudTrail. For more information, see [Logging with AWS CloudTrail for S3 Vectors](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-logging.html).

There is no charge for log delivery. You pay only for the storage of the log files at standard Amazon S3 storage rates. You also pay the normal data transfer rate when you access the log files.

### Destination bucket requirements

The destination bucket must be an Amazon S3 general purpose bucket that meets the following requirements.
- The destination bucket must be in the same AWS Region and the same AWS account as the vector bucket.
- The destination bucket must use server-side encryption with Amazon S3 managed keys (SSE-S3). Destination buckets that use SSE-KMS or DSSE-KMS default encryption aren't supported.
- The destination bucket can't have S3 Object Lock turned on.
- The destination bucket can't have Requester Pays turned on.

When you turn on logging or update the logging configuration, S3 Vectors checks the first three requirements. If the destination bucket doesn't meet one of them, the request fails with a validation error that names the requirement. S3 Vectors doesn't check for Requester Pays when you turn on or update logging. If the destination bucket has Requester Pays turned on, S3 Vectors can't deliver log files to it, and those log records are lost.

> [!NOTE]
> The following limitations apply to server access logging for S3 Vectors.  
> Server access logging for S3 Vectors is available in AWS Commercial and AWS China Regions where S3 Vectors is available.
> You configure logging for a vector bucket only. When you turn on logging, S3 Vectors logs requests to all vector indexes in the vector bucket. There is no setting for an individual vector index.
> S3 Vectors delivers server access logs only to an Amazon S3 general purpose bucket in the same AWS account and the same AWS Region as the vector bucket. Cross-account and cross-Region delivery aren't supported.
> Delivery to Amazon CloudWatch Logs isn't supported.
> Server access logging for S3 Vectors doesn't support the `SimplePrefix` log object key format. Log object keys use the date-based format. For more information, see [SimplePrefix](https://docs.aws.amazon.com/AmazonS3/latest/API/API_SimplePrefix.html).
> Server access logging for S3 Vectors doesn't support ACLs.

### Permissions for server access logging

To turn on server access logging, you need permissions on both the vector bucket and the destination bucket.
- On the vector bucket, you need `s3vectors:PutVectorBucketLogging` to turn logging on or off, and `s3vectors:GetVectorBucketLogging` to view the logging configuration.
- On the destination bucket, you need `s3:ListBucket`, `s3:GetBucketLocation`, `s3:GetEncryptionConfiguration`, and `s3:GetBucketObjectLockConfiguration`. S3 Vectors uses these permissions to check the destination bucket requirements when you turn on logging.
- If you use the Amazon S3 console to turn on logging, you also need `s3:GetBucketPolicy` and `s3:PutBucketPolicy` on the destination bucket so that the console can update the bucket policy.

Amazon S3 uses a log delivery service to write the log files. Add a bucket policy to the destination bucket that grants `s3:PutObject` to the logging service principal (`logging.s3.amazonaws.com`). Use the `aws:SourceArn` and `aws:SourceAccount` condition keys so that only logs from your vector bucket can be written. To use this policy, replace the `{{user input placeholders}}` with your own information. In the policy, `{{amzn-s3-demo-destination-bucket}}` is the destination bucket, `{{EXAMPLE-LOGGING-PREFIX}}` is the destination prefix, and `{{amzn-s3-demo-vector-bucket}}` is the vector bucket that you want to log. To log several vector buckets to the same destination bucket, list each vector bucket ARN or use a wildcard. The prefix in the `Resource` element must match the destination prefix in your logging configuration. If you use an empty destination prefix, set `Resource` to `arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}/*`.

If you use the Amazon S3 console to turn on server access logging, the console automatically updates the bucket policy on the destination bucket to grant this permission. If you turn on logging with the AWS SDKs, the AWS CLI, or the S3 Vectors API, you must add the bucket policy to the destination bucket yourself.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "S3VectorsServerAccessLogsDelivery",
            "Effect": "Allow",
            "Principal": {
                "Service": "logging.s3.amazonaws.com"
            },
            "Action": "s3:PutObject",
            "Resource": "arn:aws:s3:::{{amzn-s3-demo-destination-bucket}}/{{EXAMPLE-LOGGING-PREFIX}}*",
            "Condition": {
                "StringEquals": {
                    "aws:SourceAccount": "{{111122223333}}"
                },
                "ArnLike": {
                    "aws:SourceArn": "arn:aws:s3vectors:{{{{aws-region}}}}:{{111122223333}}:bucket/{{amzn-s3-demo-vector-bucket}}"
                }
            }
        }
    ]
}
```

> [!NOTE]
> If your destination bucket policy has `Deny` statements, make sure that they don't prevent Amazon S3 from delivering access logs.

### Turning on server access logging for a vector bucket

You can turn on server access logging by using the Amazon S3 console, the AWS CLI, or the S3 Vectors API. In the logging configuration, you must specify a destination bucket, a destination prefix, and the date source that Amazon S3 uses to partition log files by date. The destination prefix can be empty. Choose `EventTime` to partition by the time of the requests, or `DeliveryTime` to partition by the time that the log file was delivered. With `EventTime`, the time in the log file name is always `00-00-00`. With `DeliveryTime`, it is the actual delivery time.

S3 Vectors writes log files to the destination bucket under the destination prefix. Log object keys use the following format.

```
[DestinationPrefix][SourceAccountId]/[SourceRegion]/[SourceBucket]/[YYYY]/[MM]/[DD]/[YYYY]-[MM]-[DD]-[hh]-[mm]-[ss]-[UniqueString]
```

Changes to the logging configuration take time to affect the delivery of log files. After you turn on logging, some requests might not be logged right away. After you turn off logging or change the destination bucket, log records might continue to be delivered to the previous destination for some time. In all cases, the new settings eventually take effect without any further action from you.

To turn on server access logging by using the Amazon S3 console, the AWS CLI, or the S3 Vectors API, use the following procedures.

#### Using the S3 console

**To turn on server access logging for a vector bucket**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Vector buckets**.

1. In the **Vector buckets** list, choose the name of the vector bucket that you want to turn on server access logging for.

1. Choose the **Properties** tab.

1. In the **Server access logging** section, choose **Edit**.

1. Under **Server access logging**, choose **Enable**.

1. Under **Destination**, choose **Browse S3** to choose the destination bucket, or enter the destination in the format `s3://{{amzn-s3-demo-destination-bucket}}/{{EXAMPLE-LOGGING-PREFIX}}`. The prefix is required but can be empty. If you specify a prefix, we recommend that you include a forward slash (`/`) after it. S3 Vectors puts the prefix at the start of each log object key exactly as you enter it and doesn't add a slash after it. For example, with the prefix `logs`, keys begin with `logs111122223333/`.

1. Under **Source of date used in log object key format**, choose **S3 event time** or **Log file delivery time**.

1. Choose **Save changes**.

   The console also updates the bucket policy for the destination bucket to grant the `s3:PutObject` permission to the logging service principal (`logging.s3.amazonaws.com`). For more information about this bucket policy, see [Permissions for server access logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-server-logs.html#s3-vectors-server-logs-permissions).

#### Using the AWS CLI

The following AWS CLI command turns on server access logging for a vector bucket. To use this command, replace the {{user input placeholders}} with your own information.

```
aws s3vectors put-vector-bucket-logging \
  --vector-bucket-name "{{amzn-s3-demo-vector-bucket}}" \
  --vector-bucket-logging-status '{"loggingEnabled":{"targetBucket":"{{amzn-s3-demo-destination-bucket}}","targetPrefix":"{{EXAMPLE-LOGGING-PREFIX}}","targetObjectKeyFormat":{"partitionedPrefix":{"partitionDateSource":"EventTime"}}}}'
```

The following AWS CLI command returns the logging configuration of a vector bucket.

```
aws s3vectors get-vector-bucket-logging \
  --vector-bucket-name "{{amzn-s3-demo-vector-bucket}}"
```

#### Using the REST API

To turn on server access logging, use the [PutVectorBucketLogging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_PutVectorBucketLogging.html) API operation. To view the logging configuration, use the [GetVectorBucketLogging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_S3VectorBuckets_GetVectorBucketLogging.html) API operation.

### Turning off server access logging for a vector bucket

To turn off server access logging, call `PutVectorBucketLogging` with a logging status that doesn't include `loggingEnabled`. Log records that aren't delivered yet when you turn off logging might not be delivered. Log files that were already delivered stay in the destination bucket until you delete them.

To turn off server access logging by using the Amazon S3 console, use the following procedure.

**To turn off server access logging for a vector bucket**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Vector buckets**.

1. In the **Vector buckets** list, choose the name of the vector bucket that you want to turn off server access logging for.

1. Choose the **Properties** tab.

1. In the **Server access logging** section, choose **Edit**.

1. Under **Server access logging**, choose **Disable**.

1. Choose **Save changes**.

The following AWS CLI command turns off server access logging for a vector bucket. To use this command, replace the {{user input placeholders}} with your own information.

```
aws s3vectors put-vector-bucket-logging \
  --vector-bucket-name "{{amzn-s3-demo-vector-bucket}}" \
  --vector-bucket-logging-status '{}'
```

When you delete a vector bucket, S3 Vectors deletes its logging configuration.

### S3 Vectors server access log format

Server access log files consist of newline-delimited log records. Each log record represents one request and contains 28 space-delimited fields in the following order.

```
vector_bucket_arn vector_bucket_name index_arn index_name [request_time] remote_ip requester request_id operation http_status error_code bytes_sent total_time turnaround_time "referer" "user_agent" signature_version cipher_suite authentication_type host_header tls_version request_time_iso vector_provided text_provided query_texts_count filter_applied next_token_provided source_region
```

In a log record, the `request_time` field is enclosed in square brackets, and the `referer` and `user_agent` fields are enclosed in double quotation marks. A field is set to `-` when the data is unknown or unavailable, or when the field doesn't apply to the request. The following is an example log with two log records, one for a `QueryVectors` request and one for a `PutVectors` request.

```
arn:aws:s3vectors:us-east-1:111122223333:bucket/amzn-s3-demo-vector-bucket amzn-s3-demo-vector-bucket arn:aws:s3vectors:us-east-1:111122223333:bucket/amzn-s3-demo-vector-bucket/index/my-index my-index [06/Feb/2026:00:00:38 +0000] 192.0.2.3 arn:aws:sts::111122223333:assumed-role/roleName/session-name e4b1a7c2-5d3f-4a8e-9c61-2f7b0d83a5e9 S3Vectors.QueryVectors 200 - 2048 45 40 "-" "aws-cli/2.31.0" SigV4 ECDHE-RSA-AES128-GCM-SHA256 AuthHeader s3vectors.us-east-1.api.aws TLSv1.2 2026-02-06T00:00:38.000Z Yes - - Yes - us-east-1
arn:aws:s3vectors:us-east-1:111122223333:bucket/amzn-s3-demo-vector-bucket amzn-s3-demo-vector-bucket arn:aws:s3vectors:us-east-1:111122223333:bucket/amzn-s3-demo-vector-bucket/index/my-index my-index [06/Feb/2026:00:01:57 +0000] 192.0.2.3 arn:aws:sts::111122223333:assumed-role/roleName/session-name 7d2f9a61-b8c4-4e07-a35d-1c9e6f40b2d8 S3Vectors.PutVectors 200 - 2 62 58 "-" "aws-cli/2.31.0" SigV4 ECDHE-RSA-AES128-GCM-SHA256 AuthHeader s3vectors.us-east-1.api.aws TLSv1.2 2026-02-06T00:01:57.000Z - - - - - us-east-1
```

#### Log record fields

The following list describes the log record fields in the order in which they appear.

**Vector bucket ARN**  
The Amazon Resource Name (ARN) of the vector bucket that the request was made to. For requests to a vector index, this is the ARN of the vector bucket that contains the vector index.  
**Example entry**  

```
arn:aws:s3vectors:us-east-1:111122223333:bucket/amzn-s3-demo-vector-bucket
```

**Vector bucket name**  
The name of the vector bucket that the request was made to. For requests to a vector index, this is the name of the vector bucket that contains the vector index.  
**Example entry**  

```
amzn-s3-demo-vector-bucket
```

**Index ARN**  
The ARN of the vector index that the request was made to, or `-` if the request wasn't made to a vector index. For a `CreateIndex` request that doesn't succeed, this field is `-`.  
**Example entry**  

```
arn:aws:s3vectors:us-east-1:111122223333:bucket/amzn-s3-demo-vector-bucket/index/my-index
```

**Index name**  
The name of the vector index that the request specifies, or `-` if the request doesn't specify a vector index.  
**Example entry**  

```
my-index
```

**Time**  
The time at which the request was received, in Coordinated Universal Time (UTC). The format, using `strftime()` terminology, is `[%d/%b/%Y:%H:%M:%S %z]`.  
**Example entry**  

```
[06/Feb/2026:00:00:38 +0000]
```

**Remote IP**  
The apparent IP address of the requester. Intermediate proxies and firewalls might obscure the actual IP address of the machine that's making the request.  
**Example entry**  

```
192.0.2.3
```

**Requester**  
The IAM identity of the requester. If the requester used an assumed role, this field shows the assumed role.  
**Example entry**  

```
arn:aws:sts::111122223333:assumed-role/roleName/session-name
```

**Request ID**  
A UUID that S3 Vectors generates to uniquely identify each request. This is the same value as the `x-amz-request-id` response header.  
**Example entry**  

```
e4b1a7c2-5d3f-4a8e-9c61-2f7b0d83a5e9
```

**Operation**  
The S3 Vectors API operation, in the form `S3Vectors.{{operation}}`.  
**Example entry**  

```
S3Vectors.QueryVectors
```

**HTTP status**  
The numeric HTTP status code of the response.  
**Example entry**  

```
200
```

**Error Code**  
The S3 Vectors error code, or `-` if no error occurred.  
**Example entry**  

```
AccessDeniedException
```

**Bytes Sent**  
The number of response bytes sent, excluding HTTP protocol overhead, or `-` if zero.  
**Example entry**  

```
2048
```

**Total Time**  
The number of milliseconds that the request was in flight from the server's perspective. This value is measured from the time that your request is received to the time that the last byte of the response is sent. Measurements made from the client's perspective might be longer because of network latency.  
**Example entry**  

```
45
```

**Turn-Around Time**  
The number of milliseconds that S3 Vectors spent processing your request. This value is measured from the time that the last byte of your request was received until the time that the first byte of the response was sent.  
**Example entry**  

```
40
```

**Referer**  
The value of the HTTP `Referer` header, if present. This field might include unescaped quotes from the user input.  
**Example entry**  

```
"http://www.example.com/webservices"
```

**User-Agent**  
The value of the HTTP `User-Agent` header. This field might include unescaped quotes from the user input.  
**Example entry**  

```
"aws-cli/2.31.0"
```

**Signature Version**  
The signature version that was used to authenticate the request.  
**Example entry**  

```
SigV4
```

**Cipher Suite**  
The Transport Layer Security (TLS) cipher that was negotiated for the HTTPS request.  
**Example entry**  

```
ECDHE-RSA-AES128-GCM-SHA256
```

**Authentication Type**  
The type of request authentication used. `AuthHeader` indicates an authentication header.  
**Example entry**  

```
AuthHeader
```

**Host Header**  
The endpoint used to connect to S3 Vectors.  
**Example entry**  

```
s3vectors.us-east-1.api.aws
```

**TLS version**  
The TLS version that was used for the request.  
**Example entry**  

```
TLSv1.2
```

**Time (ISO 8601)**  
The time at which the request was received, in UTC, in ISO 8601 format.  
**Example entry**  

```
2026-02-06T00:00:38.000Z
```

**Vector provided**  
For `QueryVectors` requests, `Yes` if the request included a query vector. Otherwise, this field is `-`.  
**Example entry**  

```
Yes
```

**Text provided**  
For `QueryVectors` requests, `Yes` if the request included query text. Otherwise, this field is `-`.  
**Example entry**  

```
Yes
```

**Query texts count**  
For `QueryVectors` requests that include query text, the number of query text entries in the request. Otherwise, this field is `-`.  
**Example entry**  

```
2
```

**Filter applied**  
For `QueryVectors` requests, `Yes` if the request included a metadata filter. The filter contents aren't logged. Otherwise, this field is `-`.  
**Example entry**  

```
Yes
```

**Next token provided**  
For `QueryVectors` requests, `Yes` if the request included a pagination token. Otherwise, this field is `-`.  
**Example entry**  

```
Yes
```

**Source region**  
The AWS Region from which the request originated. This field shows `-` when the origin Region can't be determined, such as for requests over AWS PrivateLink, AWS Direct Connect connections, or from non-AWS IP addresses.  
**Example entry**  

```
us-east-1
```

### Requests that aren't logged

Server access logging for S3 Vectors doesn't log the following requests. S3 Vectors logs requests that are denied because the requester doesn't have permission, as long as S3 Vectors can identify the vector bucket.
- Requests that fail authentication, such as unsigned requests, requests with an invalid signature, and requests with expired credentials.
- Requests for which S3 Vectors can't identify the vector bucket, such as a request to a vector bucket that doesn't exist.
- Requests that are made to the wrong Regional endpoint for the vector bucket.
- Requests that fail input validation, such as an invalid name, ARN, request body, or parameter value.
- Most requests that S3 Vectors throttles.
- Requests that create or list vector buckets, because they aren't made to an existing vector bucket.
- Requests that delete a vector bucket, whether or not the request succeeds.

For a record of S3 Vectors API calls in your AWS account, use CloudTrail. For more information, see [Logging with AWS CloudTrail for S3 Vectors](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-logging.html).

### Managing log retention

A destination bucket that receives server access logs can accumulate many log objects over time. You can use an Amazon S3 Lifecycle configuration to set rules so that Amazon S3 automatically deletes log objects after a specified period. If you specified a destination prefix in your logging configuration, you can scope the lifecycle rule to that prefix. For example, if your log objects have the prefix `logs/`, you can create a lifecycle rule to delete all objects with that prefix after a specified number of days. For more information, see [Managing the lifecycle of objects](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html).

Keep the following behavior in mind when you manage log retention.
- If you delete a vector index or a vector bucket, the log files that were already delivered to the destination bucket remain. They are managed independently of the vector bucket. When you delete a vector bucket, S3 Vectors also deletes its logging configuration.
- If you delete the destination bucket, the logging configuration remains on the vector bucket, but S3 Vectors silently drops log records. Delivery resumes after you update the logging configuration, or after you recreate the destination bucket with the same name and it meets the destination bucket requirements. For more information, see [Destination bucket requirements](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-server-logs.html#s3-vectors-server-logs-requirements).

### Querying server access logs by using Amazon Athena

You can analyze S3 Vectors server access logs by using Amazon Athena. The following example shows how to create a database and a table in Athena, and then query the delivered log files. To use this example, replace the `{{user input placeholders}}` with your own information.

1. Open the Athena console at [https://console.aws.amazon.com/athena/](https://console.aws.amazon.com/athena/home).

1. In the query editor, run the following command to create a database. Replace `{{s3_vectors_access_logs_db}}` with the name that you want to give to your database.

   ```sql
   CREATE DATABASE {{s3_vectors_access_logs_db}}
   ```

1. Run the following command to create a table schema in the database. For `LOCATION` and `storage.location.template`, enter the destination bucket, destination prefix, account ID, AWS Region, and vector bucket name. S3 Vectors doesn't add a slash after the destination prefix, so there is no slash between the prefix and the account ID. For `projection.timestamp.range`, enter the first date that you want to query, in `yyyy/MM/dd` format.

   ```sql
   CREATE EXTERNAL TABLE {{s3_vectors_access_logs_db.s3_vectors_logs}}(
     `vector_bucket_arn` STRING,
     `vector_bucket_name` STRING,
     `index_arn` STRING,
     `index_name` STRING,
     `request_time` STRING,
     `remote_ip` STRING,
     `requester` STRING,
     `request_id` STRING,
     `operation` STRING,
     `http_status` STRING,
     `error_code` STRING,
     `bytes_sent` BIGINT,
     `total_time` STRING,
     `turnaround_time` STRING,
     `referer` STRING,
     `user_agent` STRING,
     `signature_version` STRING,
     `cipher_suite` STRING,
     `authentication_type` STRING,
     `host_header` STRING,
     `tls_version` STRING,
     `request_time_iso` STRING,
     `vector_provided` STRING,
     `text_provided` STRING,
     `query_texts_count` STRING,
     `filter_applied` STRING,
     `next_token_provided` STRING,
     `source_region` STRING)
   PARTITIONED BY (
     `timestamp` STRING)
   ROW FORMAT SERDE
     'org.apache.hadoop.hive.serde2.RegexSerDe'
   WITH SERDEPROPERTIES (
     'input.regex'='([^ ]*) ([^ ]*) ([^ ]*) ([^ ]*) \\[(.*?)\\] ([^ ]*) ([^ ]*) ([^ ]*) ([^ ]*) ([^ ]*) ([^ ]*) ([^ ]*) ([^ ]*) ([^ ]*) (\"[^\"]*\"|-) (\"[^\"]*\"|-) ([^ ]*) ([^ ]*) ([^ ]*) ([^ ]*) ([^ ]*) ([^ ]*) ([^ ]*) ([^ ]*) ([^ ]*) ([^ ]*) ([^ ]*) ([^ ]*).*$')
   STORED AS INPUTFORMAT
     'org.apache.hadoop.mapred.TextInputFormat'
   OUTPUTFORMAT
     'org.apache.hadoop.hive.ql.io.HiveIgnoreKeyTextOutputFormat'
   LOCATION
     's3://{{amzn-s3-demo-destination-bucket}}/{{logs/}}{{111122223333}}/{{{{aws-region}}}}/{{amzn-s3-demo-vector-bucket}}/'
   TBLPROPERTIES (
     'projection.enabled'='true',
     'projection.timestamp.format'='yyyy/MM/dd',
     'projection.timestamp.interval'='1',
     'projection.timestamp.interval.unit'='DAYS',
     'projection.timestamp.range'='{{2026/12/01}},NOW',
     'projection.timestamp.type'='date',
     'storage.location.template'='s3://{{amzn-s3-demo-destination-bucket}}/{{logs/}}{{111122223333}}/{{{{aws-region}}}}/{{amzn-s3-demo-vector-bucket}}/${timestamp}')
   ```

1. In the navigation pane, under **Database**, choose your database.

1. Under **Tables**, choose **Preview table** next to your table name. The **Results** pane shows data from the server access logs.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-server-logs.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-server-logs.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)
- In-page links of the source are written as absolute URLs of this page (`https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-server-logs.html#anchor`).
- The source marks user input placeholders with `{{...}}` (and `{{{{...}}}}` where the value sits inside another placeholder); they are kept verbatim.

## Related

- [working-with-s3-vectors-and-vector](./README.md)
- [Logging with AWS CloudTrail for S3 Vectors](./s3-vectors-logging.md)
- [CloudTrail log file example for S3 Vectors](./s3-vectors-cloudtrail-log-example.md)
- [Identity and Access management in S3 Vectors](./s3-vectors-access-management.md)
- [Vector buckets](./s3-vectors-buckets.md)
