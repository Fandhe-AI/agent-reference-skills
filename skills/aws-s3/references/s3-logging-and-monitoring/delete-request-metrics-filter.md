---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-request-metrics-filter.html
---

# Deleting a metrics filter

## Signature / Usage

You can delete an Amazon CloudWatch request metrics filter if you no longer need it. When you delete a filter, you stop being charged for request metrics that use that *specific filter*. However, charges still apply for any other filters that remain. 

You cannot undo a filter deletion. After you delete a filter, you can no longer use it for request metrics.

To create a request metrics filter, see the following topics:
- [Creating a CloudWatch metrics configuration for all the objects in your bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/configure-request-metrics-bucket.html)
- [Creating a metrics configuration that filters by prefix, object tag, or access point](https://docs.aws.amazon.com/AmazonS3/latest/userguide/metrics-configurations-filter.html)

### Using the S3 console

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **General purpose buckets**.

1. In the buckets list, choose the name of the bucket you want to delete a request metrics filter for.

1. Choose the **Metrics** tab.

1. Under **Bucket metrics**, choose **View additional charts**.

1. Choose the **Request metrics** tab.

1. Choose **Manage filters**.

1. Choose your filter.

> [!IMPORTANT]
> Deleting a filter cannot be undone.

1. Choose **Delete**.

   Amazon S3 deletes your filter.

### Using the REST API

You can also add metrics configurations programmatically with the Amazon S3 REST API. For more information about adding and working with metrics configurations, see the following topics in the *Amazon Simple Storage Service API Reference*:
- [PUT Bucket Metric Configuration](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketPUTMetricConfiguration.html)
- [GET Bucket Metric Configuration](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTBucketGETMetricConfiguration.html)
- [List Bucket Metric Configuration](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTListBucketMetricsConfiguration.html)
- [DELETE Bucket Metric Configuration](https://docs.aws.amazon.com/AmazonS3/latest/API/RESTDeleteBucketMetricsConfiguration.html)

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/s3_example_s3_DeleteBucketMetricsConfiguration_section.html

```bash
aws s3api delete-bucket-metrics-configuration \
    --bucket {{amzn-s3-demo-bucket}} \
    --id {{123}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-request-metrics-filter.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/delete-request-metrics-filter.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/developerguide/s3_example_s3_DeleteBucketMetricsConfiguration_section.html (retrieved 2026-12-02): the source page has no code, so the AWS CLI `delete-bucket-metrics-configuration` example (it removes the metrics configuration for the specified bucket and ID), which corresponds to the DELETE Bucket Metric Configuration operation the page links, is borrowed from the Amazon S3 Developer Guide code example "Use DeleteBucketMetricsConfiguration with a CLI".

## Related

- [README](./README.md)
- [configure-request-metrics-bucket](./configure-request-metrics-bucket.md)
- [metrics-configurations-filter](./metrics-configurations-filter.md)
- [eventnotifications](./eventnotifications.md)
- [notification-how-to-event-types-and-destinations](./notification-how-to-event-types-and-destinations.md)
