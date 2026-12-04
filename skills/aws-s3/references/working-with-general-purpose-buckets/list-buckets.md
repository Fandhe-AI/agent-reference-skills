---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/list-buckets.html
---

# Listing Amazon S3 general purpose buckets

## Signature / Usage

To return a list of general purpose buckets that you own, you can use [ListBuckets](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListBuckets.htm). You can list your buckets by using the Amazon S3 console, the AWS Command Line Interface, or the AWS SDKs. For `ListBuckets` requests using the AWS CLI, AWS SDKs, and Amazon S3 REST API, AWS accounts that use the default service quota for buckets (10,000 buckets), support both paginated and unpaginated requests. Regardless of how many buckets you have in your account, you can create page sizes between 1 and 10,000 buckets to list all of your buckets. For paginated requests, `ListBuckets` requests return both the bucket names and the corresponding AWS Regions for each bucket. The following AWS Command Line Interface and AWS SDK examples show you how to use pagination in your `ListBuckets` request. Note that some AWS SDKs assist with pagination.

**Permissions**

To list all of your general purpose buckets, you must have the `s3:ListAllMyBuckets` permission. If you're encountering an `HTTP Access Denied (403 Forbidden)` error, see [Troubleshoot access denied (403 Forbidden) errors in Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/troubleshoot-403-errors.html).

> [!IMPORTANT]
> We strongly recommend using only paginated `ListBuckets` requests. Unpaginated `ListBuckets` requests are only supported for AWS accounts set to the default general purpose bucket quota of 10,000. If you have an approved general purpose bucket quota above 10,000, you must send paginated `ListBuckets` requests to list your account’s buckets. All unpaginated `ListBuckets` requests will be rejected for AWS accounts with a general purpose bucket quota greater than 10,000.

### Using the S3 console

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **General purpose buckets**.

1. On the **General purpose buckets** tab, you can see a list of your general purpose buckets.

1. To find buckets by name, enter a bucket name in the **Find buckets by name** field.

### Using the AWS CLI

To use the AWS CLI to generate a listing of general purpose buckets, you can use the `ls` or `list-buckets` commands. The following examples show you how to create a paginated `list-buckets` request and an unpaginated `ls` request. To use these examples, replace the {{user input placeholders}}.

**Example – List all the buckets in your account by using `ls` (unpaginated)**

The following example command lists all the general purpose buckets in your account in a single non-paginated call. This call returns a list of all buckets in your account (up to 10,000 results):

```bash
$ aws s3 ls
```
For more information and examples, see [List bucket and objects](https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3-commands.html#using-s3-commands-listing-buckets).

**Example – List all the buckets in your account by using `ls` (paginated)**

The following example command makes one or more paginated calls to list all the general purpose buckets in your account, returning 100 buckets per page:

```bash
$ aws s3 ls --page-size {{100}}
```
For more information and examples, see [List bucket and objects](https://docs.aws.amazon.com/cli/latest/userguide/cli-services-s3-commands.html#using-s3-commands-listing-buckets).

**Example – List all the buckets in your account (paginated)**

The following example provides a paginated `list-buckets` command to list all the general purpose buckets in your account. The `--max-items` and `--page-size` options limit the number of buckets listed to 100 per page.

Adapted (not in the official docs): the line continuation `/` was changed to `\` so the multi-line command runs in a shell.

```
$ aws s3api list-buckets \
    --max-items {{100}} \
    --page-size {{100}}
```
If the number of items output (`--max-items`) is fewer than the total number of items returned by the underlying API calls, the output includes a continuation token, specified by the `starting-token` argument, that you can pass to a subsequent command to retrieve the next set of items. The following example shows how to use the `starting-token` value returned by the previous example. Pass the `NextToken` value from the previous output as `--starting-token` to retrieve the next 100 buckets.

Adapted (not in the official docs): `starting-code` in the official text was replaced with the `NextToken` output passed to `--starting-token`; also, the line continuation `/` was changed to `\` so the multi-line command runs in a shell.

```
$ aws s3api list-buckets \
    --max-items {{100}} \
    --page-size {{100}} \
    --starting-token {{eyJNYXJrZXIiOiBudWxsLCAiYm90b190cnVuY2F0ZV9hbW91bnQiOiAxfQ==}}
```

**Example – List all the buckets in an AWS Region (paginated)**

The following example command uses the `--bucket-region` parameter to list up to 100 buckets in an account that are in the `us-east-2` Region. Requests made to a Regional endpoint that is different from the value specified in the `--bucket-region` parameter are not supported. For example, if you want to limit the response to your buckets in `us-east-2`, you must make your request to an endpoint in `us-east-2`.

Adapted (not in the official docs): the line continuation `/` was changed to `\` so the multi-line command runs in a shell.

```bash
$ aws s3api list-buckets \
    --region {{us-east-2}} \
    --max-items {{100}} \
    --page-size {{100}} \
    --bucket-region {{us-east-2}}
```

**Example – List all the buckets that begin with a specific bucket name prefix (paginated)**

The following example command lists up to 100 buckets that have a name starting with the {{amzn-s3-demo-bucket}} prefix.

Adapted (not in the official docs): the line continuation `/` was changed to `\` so the multi-line command runs in a shell.

```bash
$ aws s3api list-buckets \
    --max-items {{100}} \
    --page-size {{100}} \
    --prefix {{amzn-s3-demo-bucket}}
```

### Using the AWS SDKs

The following examples show you how to list your general purpose buckets by using the AWS SDKs

#### SDK for Python (Boto3)

**Example – ListBuckets request (paginated)**

```python
import boto3

s3 = boto3.client('s3')
response = s3.list_buckets(MaxBuckets={{100}})
```

**Example – ListBuckets response (paginated)**

```python
import boto3

s3 = boto3.client('s3')
response = s3.list_buckets(MaxBuckets=1,ContinuationToken="{{eyJNYXJrZXIiOiBudWxsLCAiYm90b190cnVuY2F0ZV9hbW91bnQiOiAxfQ==EXAMPLE}}--")
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/list-buckets.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/list-buckets.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: SDK for Go, SDK for Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Adapted (not in the official docs): the official text says "specify the `starting-code`", but no such argument exists; it now says to pass the output `NextToken` as `--starting-token`.
- Adapted (not in the official docs): in the five `aws s3api list-buckets` examples the line continuation `/` was changed to `\` so the multi-line commands run in a shell.

## Related

- [working-with-general-purpose-buckets](./README.md)
- [view-bucket-properties](./view-bucket-properties.md)
- [empty-bucket](./empty-bucket.md)
- [delete-bucket](./delete-bucket.md)
