---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/aws-usage-report-understand.html
---

# Understanding your AWS billing and usage reports for Amazon S3

## Signature / Usage

When you use Amazon S3, we include related codes in your AWS billing and usage reports. Reviewing these codes helps you understand your Amazon S3 costs and usage patterns. Tracking and managing your expenses is essential for optimizing your costs. For more information, see [Amazon S3 pricing](https://aws.amazon.com/s3/pricing/).

Amazon S3 billing and usage reports use codes and abbreviations. For usage types in the table that follows, replace `{{region}}`, `{{region1}}`, and `{{region2}}` with abbreviations from [AWS Region billing codes](https://docs.aws.amazon.com/global-infrastructure/latest/regions/aws-region-billing-codes.html) in the *AWS Regions and Availability Zones User Guide*.

> [!NOTE]
> For the US East (N. Virginia) Region, the region prefix is omitted from usage type codes. For example, it will show `TimedStorage-ByteHrs` instead of `USE1-TimedStorage-ByteHrs`.

For S3 Multi-Region Access Points usage types in the table that follows, replace `{{regiongroup1}}` and `{{regiongroup2}}` with abbreviations from this list:
- **AP:** Asia Pacific
- **AU:** Australia
- **EU:** Europe
- **IN:** India
- **NA:** North America
- **SA:** South America

Region groups are geographical groupings of several AWS Regions. For more information, see [Regions and Availability Zones](https://aws.amazon.com/about-aws/global-infrastructure/regions_az/). For information about pricing by AWS Region, see [Amazon S3 Pricing](https://aws.amazon.com/s3/pricing/).

### AWS usage reports for Amazon S3

When you download a usage report, you can choose to aggregate usage data by hour, day, or month. The Amazon S3 usage report lists operations by usage type and AWS Region. For more detailed reports about your Amazon S3 storage usage, download dynamically generated AWS usage reports. You can choose which usage type, operation, and time period to include. You can also choose how the data is aggregated. For more information about usage reports, see [AWS Usage Report](https://docs.aws.amazon.com/cur/latest/userguide/usage-report.html)in the *AWS Data Exports User Guide*.

The Amazon S3 usage report includes the following information:
- **Service** – Amazon S3
- **Operation** – The operation performed on your bucket or object. For a detailed explanation of Amazon S3 operations, see [Tracking Operations in Your Usage Reports](#tracking-operations-in-your-usage-reports).
- **UsageType** – One of the following values:
  - A code that identifies the type of storage
  - A code that identifies the type of request
  - A code that identifies the type of retrieval
  - A code that identifies the type of data transfer
  - A code that identifies early deletions from S3 Intelligent-Tiering, S3 Standard-IA, S3 One Zone-Infrequent Access (S3 One Zone-IA), S3 Glacier Flexible Retrieval, or S3 Glacier Deep Archive storage
  - `StorageObjectCount` – The count of objects stored within a given bucket

  For a detailed explanation of Amazon S3 usage types, see [Understanding your AWS billing and usage reports for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/aws-usage-report-understand.html).
- **Resource** – The name of the bucket or table associated with the listed usage.
- **StartTime** – Start time of the day that the usage applies to, in Coordinated Universal Time (UTC).
- **EndTime** – End time of the day that the usage applies to, in Coordinated Universal Time (UTC).
- **UsageValue** – One of the following volume values. The typical unit of measurement for data is gigabytes (GB). However, depending on the service and the report, terabytes (TB) might appear instead.
  - The number of requests during the specified time period
  - The amount of data transferred
  - The amount of data stored in a given hour
  - The amount of data associated with restorations from S3 Standard-IA, S3 One Zone-IA, S3 Glacier Flexible Retrieval, or S3 Glacier Deep Archive storage

    > [!TIP]
    > For detailed information about every request that Amazon S3 receives for your objects, turn on server access logging for your buckets. For more information, see [Logging requests with server access logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html).

You can download a usage report as an XML or a comma-separated values (CSV) file. The following is an example CSV usage report opened in a spreadsheet application.

For more information, see [Understanding your AWS billing and usage reports for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/aws-usage-report-understand.html).

#### Downloading the AWS Usage Report

You can download a usage report as an XML or a CSV file.

**To download the usage report**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the title bar, choose your username or account ID, and then choose **Billing and Cost Management**.

1. In the navigation pane, choose **Legacy Pages** and choose **Cost and usage reports**.

1. Under AWS Usage Report, choose **Create a Usage Report**.

1. On the **Download usage report** page, choose the following settings:
   - **Services** – Choose **Amazon Simple Storage Service**.
   - ****Usage Types**** – For a detailed explanation of Amazon S3 usage types, see [Understanding your AWS billing and usage reports for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/aws-usage-report-understand.html).
   - ****Operation**** – For a detailed explanation of Amazon S3 operations, see [Tracking Operations in Your Usage Reports](#tracking-operations-in-your-usage-reports).
   - ****Time Period**** – The time period that you want the report to cover.
   - ****Report Granularity**** – Whether you want the report to include subtotals by the hour, by the day, or by the month.

1. Choose **Download**, choose the download format (**XML Report** or **CSV Report**), and then follow the prompts to open or save the report.

#### More info
- [Understanding your AWS billing and usage reports for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/aws-usage-report-understand.html)
- [AWS Billing reports for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/aws-billing-reports.html)

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/restoring-objects.html

```bash
aws s3api restore-object --bucket {{amzn-s3-demo-bucket}} --key {{dir1/example.obj}} --restore-request '{"Days":25,"GlacierJobParameters":{"Tier":"Standard"}}'
```

## Options / Props

The first column in the following table lists usage types that appear in your billing and usage reports. The typical unit of measurement for data is gigabytes (GB). However, depending on the service and the report, terabytes (TB) might appear instead.

| Usage Type | Units | Granularity | Description |
| --- | --- | --- | --- |
| `{{region1}}-{{region2}}-AWS-In-ABytes` | GB | Hourly | The amount of accelerated data transferred to {{region1}} from {{region2}} |
| `{{region1}}-{{region2}}-AWS-In-ABytes-T1` | GB | Hourly | The amount of T1 accelerated data transferred to {{region1}} from {{region2}}, where T1 refers to CloudFront requests to points of presence (POPs) in the United States, Europe, and Japan |
| `{{region1}}-{{region2}}-AWS-In-ABytes-T2` | GB | Hourly | The amount of T2 accelerated data transferred to {{region1}} from {{region2}}, where T2 refers to CloudFront requests to POPs in all other AWS edge locations |
| `{{region1}}-{{region2}}-AWS-In-Bytes` | GB | Hourly | The amount of data transferred to `{{region1}}` from `{{region2}}` |
| `{{region1}}-{{region2}}-AWS-Out-ABytes` | GB | Hourly | The amount of accelerated data transferred from {{region1}} to {{region2}} |
| `{{region1}}-{{region2}}-AWS-Out-ABytes-T1` | GB | Hourly | The amount of T1 accelerated data transferred from {{region1}} to {{region2}}, where T1 refers to CloudFront requests to POPs in the United States, Europe, and Japan |
| `{{region1}}-{{region2}}-AWS-Out-ABytes-T2` | GB | Hourly | The amount of T2 accelerated data transferred from {{region1}} to {{region2}}, where T2 refers to CloudFront requests to POPs in all other AWS edge locations |
| `{{region1}}-{{region2}}-AWS-Out-Bytes` | GB | Hourly | The amount of data transferred from `{{region1}}` to `{{region2}}` |
| `{{region}}-BatchOperations-Jobs ` | Count  | Hourly | The number of S3 Batch Operations jobs performed |
| `{{region}}-BatchOperations-Objects ` | Count  | Hourly | The number of object operations performed by S3 Batch Operations |
| `{{region}}-Bulk-Retrieval-Bytes` | GB | Hourly | The amount of data retrieved with Bulk S3 Glacier Flexible Retrieval or S3 Glacier Deep Archive requests |
| `{{region}}-BytesDeleted-GDA` | GB | Monthly | The amount of data deleted by a `DeleteObject` operation from S3 Glacier Deep Archive storage |
| `{{region}}-BytesDeleted-GIR` | GB | Monthly | The amount of data deleted by a `DeleteObject` operation from S3 Glacier Instant Retrieval storage. |
| `{{region}}-BytesDeleted-GLACIER` | GB | Monthly | The amount of data deleted by a `DeleteObject` operation from S3 Glacier Flexible Retrieval storage |
| `{{region}}-BytesDeleted-INT` | GB | Monthly | The amount of data deleted by a `DeleteObject` operation from S3 Intelligent-Tiering storage |
| `{{region}}-BytesDeleted-RRS` | GB | Monthly | The amount of data deleted by a `DeleteObject` operation from Reduced Redundancy Storage (RRS) storage |
| `{{region}}-BytesDeleted-SIA` | GB | Monthly | The amount of data deleted by a `DeleteObject` operation from S3 Standard-IA storage |
| `{{region}}-BytesDeleted-STANDARD` | GB | Monthly | The amount of data deleted by a `DeleteObject` operation from S3 Standard storage |
| `{{region}}-BytesDeleted-ZIA` | GB | Monthly | The amount of data deleted by a `DeleteObject` operation from S3 One Zone-IA storage |
| `{{region}}-C3DataTransfer-In-Bytes` | GB | Hourly | The amount of data transferred into Amazon S3 from Amazon EC2 within the same AWS Region |
| `{{region}}-C3DataTransfer-Out-Bytes` | GB | Hourly | The amount of data transferred from Amazon S3 to Amazon EC2 within the same AWS Region |
| `{{region}}-CloudFront-In-Bytes` | GB | Hourly | The amount of data transferred into an AWS Region from a CloudFront distribution |
| `{{region}}-CloudFront-Out-Bytes` | GB | Hourly | The amount of data transferred from an AWS Region to a CloudFront distribution |
| `{{region}}-DataTransfer-In-Bytes` | GB | Hourly | The amount of data transferred into Amazon S3 from the internet |
| `{{region}}-DataTransfer-Out-Bytes` | GB | Hourly | The amount of data transferred from Amazon S3 to the internet<sup>1</sup> |
| `{{region}}-DataTransfer-Regional-Bytes` | GB | Hourly | The amount of data transferred from Amazon S3 to AWS resources within the same AWS Region |
| `{{region}}-EarlyDelete-ByteHrs` | GB-Hours | Hourly | Prorated storage usage for objects deleted from, S3 Glacier Flexible Retrieval storage before the 90-day minimum commitment ended<sup>2</sup> |
| `{{region}}-EarlyDelete-GDA` | GB-Hours | Hourly | Prorated storage usage for objects deleted from S3 Glacier Deep Archive storage before the 180-day minimum commitment ended <sup>2</sup> |
| `{{region}}-EarlyDelete-GIR` | GB-Hours | Hourly | Prorated storage usage for objects deleted or transitioned from S3 Glacier Instant Retrieval before the 90-day minimum commitment ended. |
| `{{region}}-EarlyDelete-GIR-SmObjects` | GB-Hours | Hourly | Prorated storage usage for small objects (smaller than 128 KB) that were deleted from S3 Glacier Instant Retrieval before the 90-day minimum commitment ended. |
| `{{region}}-EarlyDelete-SIA` | GB-Hours | Hourly | Prorated storage usage for objects deleted from S3 Standard-IA before the 30-day minimum commitment ended<sup>3</sup> |
| `{{region}}-EarlyDelete-SIA-SmObjects` | GB-Hours | Hourly | Prorated storage usage for small objects (smaller than 128 KB) that were deleted from S3 Standard-IA before the 30-day minimum commitment ended<sup>3</sup> |
| `{{region}}-EarlyDelete-ZIA` | GB-Hours | Hourly | Prorated storage usage for objects deleted from S3 One Zone-IA before the 30-day minimum commitment ended<sup>3</sup> |
| `{{region}}-EarlyDelete-ZIA-SmObjects` | GB-Hours | Hourly | Prorated storage usage for small objects (smaller than 128 KB) that were deleted from S3 One Zone-IA before the 30-day minimum commitment ended<sup>3</sup> |
| `{{region}}-Expedited-Retrieval-Bytes` | GB | Hourly | The amount of data retrieved with Expedited S3 Glacier Flexible Retrieval requests |
| `Global-Bucket-Hrs-FreeTier` | Bucket | Monthly | The number of general purpose buckets in your account within the 2000 bucket account-level free tier |
| `Global-Bucket-Hrs` | Bucket | Monthly | The number of general purpose buckets in your account beyond the 2000 bucket account-level free tier |
| `{{region}}-Inventory-ObjectsListed` | Objects | Hourly | The number of objects listed for an object group (objects are grouped by bucket or prefix) with an inventory list |
| `{{region}}-Metadata-Updates` | Updates | Hourly | Per update fee for updates processed by S3 Metadata |
| `{{region}}-Metadata-Annotation-Processed-Bytes` | GB | Hourly | Data processed by the S3 Metadata annotation table |
| `{{region}}-Monitoring-Automation-INT` | Objects | Hourly | The number of unique objects monitored and auto-tiered in the S3 Intelligent-Tiering storage class |
| `{{region}}-MRAP-Out-Bytes` | GB | Hourly | The amount of data transferred through an S3 Multi-Region Access Points endpoint out of buckets in a Region (MRAP data routing pricing). |
| `{{region}}-MRAP-In-Bytes` | GB | Hourly | The amount of data transferred through an S3 Multi-Region Access Points endpoint out of buckets in a Region (MRAP data routing pricing). |
| `{{regiongroup1-regiongroup2-}}-MRAP-Out-Bytes` | GB | Hourly | The amount of data transferred through an S3 Multi-Region Access Points endpoint from a bucket in `{{regiongroup1}}` to a client in `{{regiongroup2}}` located outside of the AWS network. |
| `{{regiongroup1-regiongroup2-}}-MRAP-In-Bytes` | GB | Hourly | The amount of data transferred through an S3 Multi-Region Access Points endpoint to a bucket in `{{regiongroup1}}` from a client in `{{regiongroup2}}` located outside of the AWS network. |
| `{{region}}-OverwriteBytes-Copy-GDA` | GB | Monthly | The amount of data overwritten by a `CopyObject` operation from S3 Glacier Deep Archive storage |
| `{{region}}-OverwriteBytes-Copy-GIR` | GB | Monthly | The amount of data overwritten by a `CopyObject` operation from S3 Glacier Instant Retrieval storage. |
| `{{region}}-OverwriteBytes-Copy-GLACIER` | GB | Monthly | The amount of data overwritten by a `CopyObject` operation from S3 Glacier Flexible Retrieval storage |
| `{{region}}-OverwriteBytes-Copy-INT` | GB | Monthly | The amount of data overwritten by a `CopyObject` operation from S3 Intelligent-Tiering storage |
| `{{region}}-OverwriteBytes-Copy-RRS` | GB | Monthly | The amount of data overwritten by a `CopyObject` operation from Reduced Redundancy Storage (RRS) storage |
| `{{region}}-OverwriteBytes-Copy-SIA` | GB | Monthly | The amount of data overwritten by a `CopyObject` operation from S3 Standard-IA storage |
| `{{region}}-OverwriteBytes-Copy-STANDARD` | GB | Monthly | The amount of data overwritten by a `CopyObject` operation from S3 Standard storage |
| `{{region}}-OverwriteBytes-Copy-ZIA` | GB | Monthly | The amount of data overwritten by a `CopyObject` operation from S3 One Zone-IA storage |
| `{{region}}-OverwriteBytes-Put-GDA` | GB | Monthly | The amount of data overwritten by a `PutObject` operation from S3 Glacier Deep Archive storage |
| `{{region}}-OverwriteBytes-Put-GIR` | GB | Monthly | The amount of data overwritten by a `PutObject` operation from S3 Glacier Instant Retrieval storage. |
| `{{region}}-OverwriteBytes-Put-GLACIER` | GB | Monthly | The amount of data overwritten by a `PutObject` operation from S3 Glacier Flexible Retrieval storage |
| `{{region}}-OverwriteBytes-Put-INT` | GB | Monthly | The amount of data overwritten by a `PutObject` operation from S3 Intelligent-Tiering storage |
| `{{region}}-OverwriteBytes-Put-RRS` | GB | Monthly | The amount of data overwritten by a `PutObject` operation from Reduced Redundancy Storage (RRS) storage |
| `{{region}}-OverwriteBytes-Put-SIA` | GB | Monthly | The amount of data overwritten by a `PutObject` operation from S3 Standard-IA storage |
| `{{region}}-OverwriteBytes-Put-STANDARD` | GB | Monthly | The amount of data overwritten by a `PutObject` operation from S3 Standard storage |
| `{{region}}-OverwriteBytes-Put-ZIA` | GB | Monthly | The amount of data overwritten by a `PutObject` operation from S3 One Zone-IA storage |
| `{{region1}}-{{region2}}-S3RTC-In-Bytes` | GB | Monthly | The amount of data transferred for S3 Replication Time Control (S3 RTC) from `{{region2}}` to `{{region1}}` by the `PutObjectReplTime`, `GetObjectReplTime`, `InitiateMultipartUploadReplTime`, `UploadPartReplTime`, `CompleteMultipartUploadReplTime`, and `WriteACLReplTime` operations |
| `{{region1}}-{{region2}}-S3RTC-Out-Bytes` | GB | Monthly | The amount of data transferred for S3 Replication Time Control (S3 RTC) from `{{region1}}` to `{{region2}}` by the `PutObjectReplTime`, `GetObjectReplTime`, `InitiateMultipartUploadReplTime`, `UploadPartReplTime`, `CompleteMultipartUploadReplTime`, and `WriteACLReplTime` operations |
| `{{region}}-Annotation-TimedStorage-ByteHrs` | GB-Month | Daily | Storage for annotations, billed at the Amazon S3 Standard rate |
| `{{region}}-Requests-Annotation-Tier1` | Count | Hourly | The number of `PUT`, `COPY`, `POST`, and `LIST` requests for annotations (`PutObjectAnnotation`, `ListObjectAnnotations`). Billed per 1,000 requests. |
| `{{region}}-Requests-Annotation-Tier2` | Count | Hourly | The number of `GET` requests for annotations (`GetObjectAnnotation`). Billed per 1,000 requests. |
| `{{region}}-Requests-GDA-Tier1` | Count | Hourly | The number of `PUT`, `COPY`, `POST`, `CreateMultipartUpload`, `UploadPart`, or `CompleteMultipartUpload` requests on S3 Glacier Deep Archive objects <sup>6</sup> |
| `{{region}}-Requests-GDA-Tier2` | Count | Hourly | The number of `GET` and `HEAD` requests on S3 Glacier Deep Archive objects |
| `{{region}}-Requests-GDA-Tier3` | Count | Hourly | The number of S3 Glacier Deep Archive standard restore requests |
| `{{region}}-Requests-GDA-Tier5` | Count | Hourly | The number of Bulk S3 Glacier Deep Archive restore requests |
| `{{region}}-Requests-GIR-Tier1` | Count | Hourly | The number of `PUT`, `COPY`, or `POST` requests on S3 Glacier Instant Retrieval objects. |
| `{{region}}-Requests-GIR-Tier2` | Count | Hourly | The number of `GET` and all other non-S3 Glacier Instant Retrieval-Tier1 requests on S3 Glacier Instant Retrieval objects. |
| `{{region}}-Requests-GLACIER-Tier1` | Count | Hourly | The number of `PUT`, `COPY`, `POST`, `CreateMultipartUpload`, `UploadPart`, or `CompleteMultipartUpload` requests on S3 Glacier Flexible Retrieval objects <sup>6</sup> |
| `{{region}}-Requests-GLACIER-Tier2` | Count | Hourly | The number of GET and all other requests not listed on S3 Glacier Flexible Retrieval objects |
| `{{region}}-Requests-INT-Tier1` | Count | Hourly | The number of `PUT`, `COPY`, or `POST` requests on S3 Intelligent-Tiering objects |
| `{{region}}-Requests-INT-Tier2` | Count | Hourly | The number of `GET` and all other non-Tier1 requests for S3 Intelligent-Tiering objects |
| `{{region}}-Requests-SIA-Tier1` | Count | Hourly | The number of `PUT`, `COPY`, or `POST` requests on S3 Standard-IA objects |
| `{{region}}-Requests-SIA-Tier2` | Count | Hourly | The number of `GET` and all other non-S3 Glacier Instant Retrieval-Tier1 requests on S3 Standard-IA objects |
| `{{region}}-Requests-Tier1` | Count | Hourly | The number of `PUT`, `COPY`, or `POST` requests for S3 Standard, RRS, and tags, plus `LIST` requests for all buckets and objects |
| `{{region}}-Requests-Tier2` | Count | Hourly | The number of `GET` and all other non-Tier1 requests |
| `{{region}}-Requests-Tier3` | Count | Hourly | The number of lifecycle requests to S3 Glacier Flexible Retrieval or S3 Glacier Deep Archive and standard S3 Glacier Flexible Retrieval restore requests |
| `{{region}}-Requests-Tier4` | Count | Hourly | The number of lifecycle transitions to S3 Glacier Instant Retrieval, S3 Intelligent-Tiering, S3 Standard-IA, or S3 One Zone-IA storage |
| `{{region}}-Requests-Tier5` | Count | Hourly | The number of Bulk S3 Glacier Flexible Retrieval restore requests |
| `{{region}}-Requests-Tier6` | Count | Hourly | The number of Expedited S3 Glacier Flexible Retrieval restore requests |
| `{{region}}-Requests-Tier8` | Count | Hourly | The number of S3 Access Grants requests |
| `{{region}}-Requests-XZ-Tier1` | Count | Hourly | The number of `PUT` or `COPY` requests on S3 Express One Zone objects |
| `{{region}}-Requests-XZ-Tier2` | Count | Hourly | The number of `GET` and all other non-S3 Express One Zone-Tier1 requests on S3 Express One Zone objects |
| `{{region}}-Requests-ZIA-Tier1` | Count | Hourly | The number of `PUT`, `COPY`, or `POST` requests on S3 One Zone-IA objects |
| `{{region}}-Requests-ZIA-Tier2` | Count | Hourly | The number of `GET` and all other non-S3 One Zone-IA-Tier1 requests on S3 One Zone-IA objects |
| `{{region}}-Retrieval-GIR` | GB | Hourly | The amount of data retrieved from S3 Glacier Instant Retrieval storage. |
| `{{region}}-Retrieval-SIA` | GB | Hourly | The amount of data retrieved from S3 Standard-IA storage |
| `{{region}}-Retrieval-XZ` | GB | Hourly | The portion of the data that exceeds 512 KB in a given retrieval request (`PUT` or `COPY`) with S3 Express One Zone storage |
| `{{region}}-Retrieval-ZIA` | GB | Hourly | The amount of data retrieved from S3 One Zone-IA storage |
| `{{region}}-S3DSSE-In-Bytes` | GB | Monthly | The amount of data dual-encrypted by Amazon S3 |
| `{{region}}-S3DSSE-Out-Bytes` | GB | Monthly | The amount of dual-encrypted data decrypted by Amazon S3 |
| `{{region}}-S3G-DataTransfer-In-Bytes` | GB | Hourly | The amount of data transferred into Amazon S3 to restore objects from S3 Glacier Flexible Retrieval or S3 Glacier Deep Archive storage |
| `{{region}}-S3G-DataTransfer-Out-Bytes` | GB | Hourly | The amount of data transferred from Amazon S3 to transition objects to S3 Glacier Flexible Retrieval or S3 Glacier Deep Archive storage |
| `{{region}}-Select-Returned-Bytes` | GB | Hourly | The amount of data returned with Select requests from S3 Standard storage |
| `{{region}}-Select-Returned-GIR-Bytes` | GB | Hourly | The amount of data returned with Select requests from S3 Glacier Instant Retrieval storage. |
| `{{region}}-Select-Returned-INT-Bytes` | GB | Hourly | The amount of data returned with Select requests from S3 Intelligent-Tiering storage |
| `{{region}}-Select-Returned-SIA-Bytes` | GB | Hourly | The amount of data returned with Select requests from S3 Standard-IA storage |
| `{{region}}-Select-Returned-ZIA-Bytes` | GB | Hourly | The amount of data returned with Select requests from S3 One Zone-IA storage |
| `{{region}}-Select-Scanned-Bytes` | GB | Hourly | The amount of data scanned with Select requests from S3 Standard storage |
| `{{region}}-Select-Scanned-GIR-Bytes` | GB | Hourly | The amount of data scanned with Select requests from S3 Glacier Instant Retrieval storage. |
| `{{region}}-Select-Scanned-INT-Bytes` | GB | Hourly | The amount of data scanned with Select requests from S3 Intelligent-Tiering storage |
| `{{region}}-Select-Scanned-SIA-Bytes` | GB | Hourly | The amount of data scanned with Select requests from S3 Standard-IA storage |
| `{{region}}-Select-Scanned-ZIA-Bytes` | GB | Hourly | The amount of data scanned with Select requests from S3 One Zone-IA storage |
| `{{region}}-Standard-Retrieval-Bytes` | GB | Hourly | The amount of data retrieved with standard S3 Glacier Flexible Retrieval or S3 Glacier Deep Archive requests |
| `{{region}}-StorageAnalytics-ObjCount` | Objects | Hourly | The number of unique objects monitored in each Storage Class Analysis configuration. |
| `{{region}}-StorageLens-ObjCount` | Objects | Daily | The number of unique objects in each S3 Storage Lens dashboard that are tracked by S3 Storage Lens advanced metrics and recommendations. |
| `{{region}}-StorageLensFreeTier-ObjCount` | Objects | Daily | The number of unique objects in each S3 Storage Lens dashboard that are tracked by S3 Storage Lens usage metrics. |
| `StorageObjectCount` | Count | Daily | The number of objects stored within a given bucket |
| `{{region}}-Tables-CompactedObjects` | Objects | Hourly | The number of objects compacted in Amazon S3 table buckets using the `binpack` compaction strategy in an Amazon S3 Tables compaction job. |
| `{{region}}-Tables-SortCompactedObjects-` | Objects | Hourly | The number of objects compacted in Amazon S3 table buckets using `sort` or `z-order` compaction strategies in an Amazon S3 Tables compaction job. |
| `{{region}}-Tables-MonitoredObjects ` | Objects | Hourly | The number of objects in Amazon S3 table buckets |
| `{{region}}-Tables-ProcessedBytes` | GB | Hourly | The amount of data processed for compaction in Amazon S3 table buckets |
| `{{region}}-Tables-Requests-Tier1` | Count | Hourly | The number of PUT requests on Amazon S3 table buckets |
| `{{region}}-Tables-Requests-Tier2` | Count | Hourly | The number of GET and all other non-Tier1 requests on Amazon S3 table buckets |
| `{{region}}-Tables-TimedStorage-ByteHrs` | GB-Month | Daily | The number of GB-months that data was stored in Amazon S3 table buckets |
| `{{region}}-TagStorage-TagHrs` | Tag-Hours | Daily | The total of tags on all objects in the bucket reported by hour |
| `{{region}}-TimedStorage-ByteHrs` | GB-Month | Daily | The number of GB-months that data was stored in S3 Standard storage |
| `{{region}}-TimedStorage-GDA-ByteHrs` | GB-Month | Daily | The number of GB-months that data was stored in S3 Glacier Deep Archive storage |
| `{{region}}-TimedStorage-GDA-Staging` | GB-Month | Daily | The number of GB-months that data was stored in S3 Glacier Deep Archive staging storage |
| `{{region}}-TimedStorage-GIR-ByteHrs` | GB-Month | Daily | The number of GB-months that data was stored in S3 Glacier Instant Retrieval storage. |
| `{{region}}-TimedStorage-GIR-SmObjects` | GB-Month | Daily | The number of GB-months that small objects (smaller than 128 KB) were stored in S3 Glacier Instant Retrieval storage. |
| `{{region}}-TimedStorage-GlacierByteHrs` | GB-Month | Daily | The number of GB-months that data was stored in S3 Glacier Flexible Retrieval storage |
| `{{region}}-TimedStorage-GlacierStaging` | GB-Month | Daily | The number of GB-months that data was stored in S3 Glacier Flexible Retrieval staging storage |
| `{{region}}-TimedStorage-INT-FA-ByteHrs` | GB-Month | Daily | The number of GB-months that data was stored in the Frequent Access tier of S3 Intelligent-Tiering storage<sup>5</sup> |
| `{{region}}-TimedStorage-INT-IA-ByteHrs` | GB-Month | Daily | The number of GB-months that data was stored in the Infrequent Access tier of S3 Intelligent-Tiering storage |
| `{{region}}-TimedStorage-INT-AA-ByteHrs` | GB-Month | Daily | The number of GB-months that data was stored in the Archive Access tier of S3 Intelligent-Tiering storage |
| `{{region}}-TimedStorage-INT-AIA-ByteHrs` | GB-Month | Daily | The number of GB-months that data was stored in the Archive Instant Access tier of S3 Intelligent-Tiering storage |
| `{{region}}-TimedStorage-INT-DAA-ByteHrs` | GB-Month | Daily | The number of GB-months that data was stored in the Deep Archive Access tier of S3 Intelligent-Tiering storage |
| `{{region}}-TimedStorage-RRS-ByteHrs` | GB-Month | Daily | The number of GB-months that data was stored in Reduced Redundancy Storage (RRS) storage |
| `{{region}}-TimedStorage-SIA-ByteHrs` | GB-Month | Daily | The number of GB-months that data was stored in S3 Standard-IA storage |
| `{{region}}-TimedStorage-SIA-SmObjects` | GB-Month | Daily | The number of GB-months that small objects (smaller than 128 KB) were stored in S3 Standard-IA storage<sup>4</sup> |
| `{{region}}-TimedStorage-XZ-ByteHrs` | GB-Month | Daily | The number of GB-months that data was stored in S3 Express One Zone storage |
| `{{region}}-TimedStorage-ZIA-ByteHrs` | GB-Month | Daily | The number of GB-months that data was stored in S3 One Zone-IA storage |
| `{{region}}-TimedStorage-ZIA-SmObjects` | GB-Month | Daily | The number of GB-months that small objects (smaller than 128 KB) were stored in S3 One Zone-IA storage |
| `{{region}}-Upload-XZ` | GB | Hourly | The amount of data that exceeds 512 KB in a given upload request (`PUT` or `COPY`) with S3 Express One Zone |

**Notes**

1. The `Global-Bucket-Hrs` and `Global-Bucket-Hrs-FreeTier` usage types apply to general purpose buckets in commercial AWS Regions and AWS GovCloud (US).

1. If you terminate a transfer before completion, the amount of data that is transferred might exceed the amount of data that your application receives. This discrepancy can occur because a transfer termination request cannot be executed instantaneously, and some amount of data might be in transit, pending execution of the termination request. This data in transit is billed as data transferred "out."

1. For objects archived to S3 Glacier Instant Retrieval, S3 Glacier Flexible Retrieval, or S3 Glacier Deep Archive storage classes that are deleted, overwritten, or transitioned before their minimum storage commitment period (90 days for S3 Glacier Instant Retrieval and S3 Glacier Flexible Retrieval, 180 days for S3 Glacier Deep Archive), a prorated charge per gigabyte applies for the remaining days. These charges are reflected as `EarlyDelete-GIR`, `EarlyDelete-ByteHrs`, and `EarlyDelete-GDA` usage types respectively on your bill.

1. For objects that are in S3 Standard-IA or S3 One Zone-IA storage, when they are deleted, overwritten, or transitioned to a different storage class before 30 days, there is a prorated charge per gigabyte for the remaining days.

1. For small objects (smaller than 128 KB) that are in S3 Standard-IA or S3 One Zone-IA storage, when they are deleted, overwritten, or transitioned to a different storage class before 30 days, there is a prorated charge per gigabyte for the remaining days.

1. There is no minimum billable object size for objects in the S3 Intelligent-Tiering storage class. Objects that are smaller than 128 KB are not monitored or eligible for auto-tiering. Smaller objects are always stored in the S3 Intelligent-Tiering Frequent Access tier.

1. When you initiate a `CreateMultipartUpload`, `UploadPart`, or `UploadPartCopy` request to either the S3 Glacier Flexible Retrieval or S3 Glacier Deep Archive storage classes, requests are billed at S3 Standard request rates until you complete the multipart upload. After the upload is completed, the single `CompleteMultipartUpload` request is billed at the `PUT` rate for the destination S3 Glacier storage. In-progress multipart upload parts for a `PUT` to the S3 Glacier Flexible Retrieval storage class are billed as S3 Glacier Flexible Retrieval Staging Storage at S3 Standard storage rates until the upload is completed. Similarly, in-progress multipart upload parts for a `PUT` to the S3 Glacier Deep Archive storage class are billed as S3 Glacier Deep Archive Staging Storage at S3 Standard storage rates until the upload is completed.

1. S3 Express One Zone applies a flat per-request charge for request sizes up to 512 KB. An additional per GB charge is applied for `PUT` requests and `GET` requests for the portion of request greater than 512 KB.

1. For information about supported features for S3 Express One Zone storage class, see [Amazon S3 features not supported by directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-express-differences.html#s3-express-differences-unsupported-features).

1. Usage types with units that are billed in GB are calculated in bytes in the usage reports.

1. A GB-Month is derived by taking the total number of GB-hours, aggregating these over the course of a month, and then dividing by the number of hours in that month. To learn more see, [Frequently Asked Questions: How will I be charged and billed for my use of Amazon S3?](https://aws.amazon.com/s3/faqs/#Billing)

   > [!NOTE]
   > In general, S3 bucket owners are billed for requests with HTTP `200 OK` successful responses and HTTP `4XX` client error responses. Bucket owners aren't billed for HTTP `5XX` server error responses, such as HTTP `503 Slow Down` errors. For more information on S3 error codes under HTTP `3XX` and `4XX` status codes that aren't billed, see [Billing for Amazon S3 error responses](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ErrorCodeBilling.html). For more information about billing charges if your bucket is configured as a Requester Pays bucket, see [How Requester Pays charges work](https://docs.aws.amazon.com/AmazonS3/latest/userguide/RequesterPaysBuckets.html#ChargeDetails).

### Tracking Operations in Your Usage Reports

Operations describe the action taken on your AWS object or bucket by the specified usage type. Operations are indicated by self-explanatory codes, such as `PutObject` or `ListBucket`. To see which actions on your bucket generated a specific type of usage, use these codes. When you create a usage report, you can choose to include **All Operations**, or a specific operation, for example, `GetObject`, to report on.

### More info
- [AWS usage reports for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/aws-usage-report.html)
- [AWS Billing reports for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/aws-billing-reports.html)
- [Amazon S3 Pricing](https://aws.amazon.com/s3/pricing/)
- [Amazon S3 FAQs](https://aws.amazon.com/s3/faqs/#billing)

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/aws-usage-report-understand.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/aws-usage-report-understand.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/aws-usage-report.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/aws-usage-report.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "AWS usage reports for Amazon S3" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/restoring-objects.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page lists usage types for data restored from S3 Glacier Flexible Retrieval or S3 Glacier Deep Archive, and the borrowed command restores an archived object.
- Corrected from the official docs: the source says "https://docs.aws.amazon.com/AmazonS3/latest/userguide/aws-usage-report-understand.html#aws-usage-report-understand-operations"; the link points to the section "Tracking Operations in Your Usage Reports" of this same page after the merge of "AWS usage reports for Amazon S3", so it is written as the in-page anchor `#tracking-operations-in-your-usage-reports`.

- Source inconsistency: the footnote references in the source's usage-type table do not line up with the footnote list below the table (for example, `<sup>1</sup>` on `{{region}}-DataTransfer-Out-Bytes` points at the note on `Global-Bucket-Hrs`, and the `Global-Bucket-Hrs` rows carry no reference). The table is kept verbatim; read each reference against the matching note by topic.
- Source inconsistency: the source describes `{{region}}-MRAP-In-Bytes` as data transferred "out of buckets in a Region" (identical to `MRAP-Out-Bytes`), describes `{{region}}-Requests-SIA-Tier2` with "non-S3 Glacier Instant Retrieval-Tier1 requests", and describes `{{region}}-Retrieval-XZ` retrievals as "(`PUT` or `COPY`)". These look like errors in the source and are kept verbatim.

## Related

- [README](./README.md)
