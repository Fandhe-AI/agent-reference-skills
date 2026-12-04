---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration-examples.html
---

# Enabling and using S3 Transfer Acceleration

## Signature / Usage

You can use Amazon S3 Transfer Acceleration to transfer files quickly and securely over long distances between your client and an S3 general purpose bucket. You can enable Transfer Acceleration using the S3 console, the AWS Command Line Interface (AWS CLI), API, or the AWS SDKs.

This section provides examples of how to enable Amazon S3 Transfer Acceleration on a bucket and use the acceleration endpoint for the enabled bucket.

For more information about Transfer Acceleration requirements, see [Configuring fast, secure file transfers using Amazon S3 Transfer Acceleration](https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration.html).

### Using the S3 console

> [!NOTE]
> If you want to compare accelerated and non-accelerated upload speeds, open the [Amazon S3 Transfer Acceleration Speed Comparison tool](https://s3-accelerate-speedtest.s3-accelerate.amazonaws.com/en/accelerate-speed-comparsion.html).
>
> The Speed Comparison tool uses multipart upload to transfer a file from your browser to various AWS Regions with and without Amazon S3 transfer acceleration. You can compare the upload speed for direct uploads and transfer accelerated uploads by Region.

**To enable transfer acceleration for an S3 general purpose bucket**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **General purpose buckets**.

1. In the **General purpose buckets** list, choose the name of the bucket that you want to enable transfer acceleration for.

1. Choose **Properties**.

1. Under **Transfer acceleration**, choose **Edit**.

1. Choose **Enable**, and choose **Save changes**.

**To access accelerated data transfers**

1. After Amazon S3 enables transfer acceleration for your bucket, view the **Properties** tab for the bucket.

1. Under **Transfer acceleration**, **Accelerated endpoint** displays the transfer acceleration endpoint for your bucket. Use this endpoint to access accelerated data transfers to and from your bucket.

   If you suspend transfer acceleration, the accelerate endpoint no longer works.

### Using the AWS CLI

The following are examples of AWS CLI commands used for Transfer Acceleration. For instructions on setting up the AWS CLI, see [Developing with Amazon S3 using the AWS CLI](https://docs.aws.amazon.com/AmazonS3/latest/API/setup-aws-cli.html) in the *Amazon S3 API Reference*.

#### Enabling Transfer Acceleration on a bucket

Use the AWS CLI [put-bucket-accelerate-configuration](https://docs.aws.amazon.com/cli/latest/reference/s3api/put-bucket-accelerate-configuration.html) command to enable or suspend Transfer Acceleration on a bucket.

The following example sets `Status=Enabled` to enable Transfer Acceleration on a bucket named `{{amzn-s3-demo-bucket}}`. To suspend Transfer Acceleration, use `Status=Suspended`.

**Example**

```
$ aws s3api put-bucket-accelerate-configuration --bucket {{amzn-s3-demo-bucket}} --accelerate-configuration Status=Enabled
```

#### Using Transfer Acceleration

You can direct all Amazon S3 requests made by `s3` and `s3api` AWS CLI commands to the accelerate endpoint: `s3-accelerate.amazonaws.com`. To do this, set the configuration value `use_accelerate_endpoint` to `true` in a profile in your AWS Config file. Transfer Acceleration must be enabled on your bucket to use the accelerate endpoint.

All requests are sent using the virtual style of bucket addressing: `{{amzn-s3-demo-bucket}}.s3-accelerate.amazonaws.com`. Any `ListBuckets`, `CreateBucket`, and `DeleteBucket` requests are not sent to the accelerate endpoint because the endpoint doesn't support those operations.

For more information about `use_accelerate_endpoint`, see [AWS CLI S3 Configuration](https://docs.aws.amazon.com/cli/latest/topic/s3-config.html) in the *AWS CLI Command Reference*.

The following example sets `use_accelerate_endpoint` to `true` in the default profile.

**Example**

```
$ aws configure set default.s3.use_accelerate_endpoint true
```

If you want to use the accelerate endpoint for some AWS CLI commands but not others, you can use either one of the following two methods:

- Use the accelerate endpoint for any `s3` or `s3api` command by setting the `--endpoint-url` parameter to `https://s3-accelerate.amazonaws.com`.
- Set up separate profiles in your AWS Config file. For example, create one profile that sets `use_accelerate_endpoint` to `true` and a profile that does not set `use_accelerate_endpoint`. When you run a command, specify which profile you want to use, depending upon whether you want to use the accelerate endpoint.

#### Uploading an object to a bucket enabled for Transfer Acceleration

The following example uploads a file to a bucket named `{{amzn-s3-demo-bucket}}` that's been enabled for Transfer Acceleration by using the default profile that has been configured to use the accelerate endpoint.

**Example**

```
$ aws s3 cp {{file.txt}} s3://{{{{amzn-s3-demo-bucket}}/key-name}} --region {{region}}
```

The following example uploads a file to a bucket enabled for Transfer Acceleration by using the `--endpoint-url` parameter to specify the accelerate endpoint.

**Example**

```
$ aws configure set s3.addressing_style virtual
$ aws s3 cp {{file.txt}} s3://{{{{amzn-s3-demo-bucket}}/key-name}} --region {{region}} --endpoint-url https://s3-accelerate.amazonaws.com
```

### Using the AWS SDKs

The following are examples of using Transfer Acceleration to upload objects to Amazon S3 using the AWS SDK. Some of the AWS SDK supported languages (for example, Java and .NET) use an accelerate endpoint client configuration flag so you don't need to explicitly set the endpoint for Transfer Acceleration to `{{bucket-name}}.s3-accelerate.amazonaws.com`.

#### JavaScript

For an example of enabling Transfer Acceleration by using the AWS SDK for JavaScript, see [PutBucketAccelerateConfiguration command](https://docs.aws.amazon.com/AWSJavaScriptSDK/v3/latest/client/s3/command/PutBucketAccelerateConfigurationCommand/) in the *AWS SDK for JavaScript API Reference*.

#### Python (Boto)

For an example of enabling Transfer Acceleration by using the AWS SDK for Python (Boto3), see [put\_bucket\_accelerate\_configuration](https://docs.aws.amazon.com/boto3/latest/reference/services/s3.html#S3.Client.put_bucket_accelerate_configuration) in the *AWS SDK for Python (Boto3) API Reference*.

#### Other

For information about using other AWS SDKs, see [Sample Code and Libraries](https://aws.amazon.com/code/).

### Using the REST API

Use the REST API `PutBucketAccelerateConfiguration` operation to enable accelerate configuration on an existing bucket.

For more information, see [PutBucketAccelerateConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketAccelerateConfiguration.html) in the *Amazon Simple Storage Service API Reference*.

### Speed Comparison tool

You can use the [Amazon S3 Transfer Acceleration Speed Comparison tool](https://s3-accelerate-speedtest.s3-accelerate.amazonaws.com/en/accelerate-speed-comparsion.html) to compare accelerated and non-accelerated upload speeds across Amazon S3 Regions. The Speed Comparison tool uses multipart uploads to transfer a file from your browser to various Amazon S3 Regions with and without using Transfer Acceleration.

You can access the Speed Comparison tool by using either of the following methods:

- Copy the following URL into your browser window, replacing `{{region}}` with the AWS Region that you are using (for example, `us-west-2`) and `{{{{amzn-s3-demo-bucket}}}}` with the name of the bucket that you want to evaluate:

  `https://s3-accelerate-speedtest.s3-accelerate.amazonaws.com/en/accelerate-speed-comparsion.html?region={{region}}&origBucketName={{{{amzn-s3-demo-bucket}}}}`

  For a list of the Regions supported by Amazon S3, see [Amazon S3 endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/s3.html) in the *AWS General Reference*.

- Use the Amazon S3 console.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration-examples.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration-examples.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration-speed-comparison.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/transfer-acceleration-speed-comparison.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Speed Comparison tool" (decision 2026-12-02).
- Dropped languages: .NET, Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).

## Related

- [working-with-general-purpose-buckets](./README.md)
- [transfer-acceleration-getting-started](./transfer-acceleration-getting-started.md)
- [requesterpaysbuckets](./requesterpaysbuckets.md)
- [requesterpaysexamples](./requesterpaysexamples.md)
