---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-create-lc.html
---

# Creating and managing a Lifecycle configuration for your directory bucket

## Signature / Usage

You can create a lifecycle configuration for directory buckets by using the AWS Command Line Interface (AWS CLI), AWS SDKs and REST APIs.

### Using the AWS CLI

You can use the following AWS CLI commands to manage S3 Lifecycle configurations:
- `put-bucket-lifecycle-configuration`
- `get-bucket-lifecycle-configuration`
- `delete-bucket-lifecycle`

For instructions on setting up the AWS CLI, see [Developing with Amazon S3 using the AWS CLI](https://docs.aws.amazon.com/AmazonS3/latest/API/setup-aws-cli.html) in the *Amazon S3 API Reference*.

The Amazon S3 Lifecycle configuration is an XML file. But when you're using the AWS CLI, you cannot specify the XML format. You must specify the JSON format instead. The following are example XML lifecycle configurations and the equivalent JSON configurations that you can specify in an AWS CLIcommand.

The following AWS CLI example puts a lifecycle configuration policy on a directory bucket. This policy specifies that all objects that have the flagged prefix (myprefix) and are the defined object size expire after 7 days. To use this example, replace each {{user input placeholder}} with your own information.

Save the lifecycle configuration policy to a JSON file. In this example, the file is named lifecycle1.json.

**Example**

Adapted (not in the official docs): `"Prefix": {{"myprefix/"}}` is written as `"Prefix": "myprefix/"` (valid JSON).

```json
{
    "Rules": [
        {
        "Expiration": {
            "Days": 7
        },
        "ID": "Lifecycle expiration rule",
        "Filter": {
            "And": {
                "Prefix": "myprefix/",
                "ObjectSizeGreaterThan": 500,
                "ObjectSizeLessThan": 64000
            }
        },
        "Status": "Enabled"
    }
    ]
}
```

Submit the JSON file as part of the `put-bucket-lifecycle-configuration` CLI command. To use this command, replace each {{user input placeholder}} with your own information.

Adapted (not in the official docs): `file:{{//lc-policy.json}}` is written as `file://lifecycle1.json` (the file name used in the preceding step) (a `file://` URI).

```bash
aws s3api put-bucket-lifecycle-configuration --region {{us-west-2}} --profile default --bucket {{amzn-s3-demo-bucket--usw2-az1--x-s3}} --lifecycle-configuration file://lifecycle1.json --checksum-algorithm {{crc32c}} 
```

**Example**

```xml
<LifecycleConfiguration>
    <Rule>
        <ID>Lifecycle expiration rule</ID>
        <Filter>
            <And>
                <Prefix>myprefix/</Prefix>
                <ObjectSizeGreaterThan>500</ObjectSizeGreaterThan>
                <ObjectSizeLessThan>64000</ObjectSizeLessThan>
            </And>
        </Filter>
        <Status>Enabled</Status>     
        <Expiration>
             <Days>7</Days>
        </Expiration>
    </Rule>
</LifecycleConfiguration>
```

### Using the AWS SDKs

#### SDK for Python (Boto3)

**Example**

```python
import boto3

client = boto3.client("s3", region_name="us-west-2")
bucket_name = 'amzn-s3-demo-bucket--usw2-az1--x-s3'

client.put_bucket_lifecycle_configuration(
    Bucket=bucket_name,
    ChecksumAlgorithm='CRC32',
    LifecycleConfiguration={
        'Rules': [
            {
                'ID': 'lc',
                'Filter': {
                    'And': {
                        'Prefix': 'foo/',
                        'ObjectSizeGreaterThan': 1000000,
                        'ObjectSizeLessThan': 100000000,
                    }
                },
                'Status': 'Enabled',
                'Expiration': {
                    'Days': 1
                }
            },
            {
                'ID': 'abortmpu',
                'Filter': {
                    'Prefix': 'bar/'
                },
                'Status': 'Enabled',
                'AbortIncompleteMultipartUpload': {
                    'DaysAfterInitiation': 5
                }
            }
        ]
    }
)

result = client.get_bucket_lifecycle_configuration(
    Bucket=bucket_name
)

client.delete_bucket_lifecycle(
    Bucket=bucket_name
)
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-create-lc.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-bucket-create-lc.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Dropped languages: .NET, Go, Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Destructive: the lifecycle examples expire (delete) the objects that match the prefix and size filters after the stated days (7 days in the AWS CLI example, 1 day in the Python example), and `delete-bucket-lifecycle` / `delete_bucket_lifecycle` removes the lifecycle configuration. Check the filters and the target bucket before running them.
- Adapted (not in the official docs): in the AWS CLI example, the JSON `Prefix` value is the quoted string `"myprefix/"` and the `--lifecycle-configuration` argument is `file://lifecycle1.json`; the source wraps both in `{{...}}` placeholder markers, which makes the JSON and the `file://` URI invalid.

## Related

- [Working with S3 Lifecycle for directory buckets](./directory-buckets-objects-lifecycle.md)
- [Managing directory bucket policies](./directory-bucket-bucket-policy.md)
- [Deleting a directory bucket](./directory-bucket-delete.md)
- [working-with-directory-buckets](./README.md)
