---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html
---

# Checking object integrity in Amazon S3

## Signature / Usage

Amazon S3 provides a range of data protection capabilities throughout an object's storage lifecycle. With Amazon S3, you can use checksum values to verify the integrity of the data that you upload or download. In addition, you can request that another checksum value be calculated for any object that you store in S3.

When uploading, copying, or managing your data, you can choose from several supported checksum algorithms:
- CRC-64/NVME (`CRC64NVME`)

> [!NOTE]
> The `CRC64NVME` checksum algorithm is the default checksum algorithm used for checksum calculations.
- CRC-32 (`CRC32`)
- CRC-32C (`CRC32C`)
- SHA-1 (`SHA1`)
- SHA-256 (`SHA256`)
- MD5 (`MD5`)
- XXHash64 (`XXHASH64`)
- XXHash3 (`XXHASH3`)
- XXHash128 (`XXHASH128`)
- SHA-512 (`SHA512`)

> [!NOTE]
> You can provide a precalculated MD5 checksum using the `x-amz-checksum-md5` header. AWS SDKs do not automatically calculate MD5 checksums. For multipart uploads, the Compute checksum operation in S3 Batch Operations can calculate full object MD5 checksums for objects at rest. The legacy `Content-MD5` header remains available for single part uploads using SSE-S3 encryption.

When you upload an object to S3, you can specify the usage of any of these checksum algorithms. For uploads, all AWS-owned clients calculate a checksum of the object and send it with the upload request. S3 then independently calculates a checksum value of the object on the server-side, and validates it with the provided value before storing the object and checksum value. You can also provide precalculated values for these checksum algorithms when you a perform a single part upload or multipart upload (using the full object checksum type for multipart uploads). To use precalculated values with multiple objects, use the AWS CLI or AWS SDKs.

Alternatively, if you want to verify datasets in S3 without the need to restore or download data, you can use the **Compute checksum** operation with S3 Batch Operations. The **Compute checksum** operation allows you to efficiently verify billions of objects in one job request. When the **Compute checksum** operation is performed, S3 calculates the checksum values for a list of objects, at rest. At the end of the job request, you’ll receive an automatically generated integrity report (also known as a completion report) that you can use to confirm that your data set remains intact.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity-at-rest.html

Adapted (not in the official docs): the `--manifest` option is removed; `--manifest` and `--manifest-generator` are mutually exclusive in `CreateJob`, and this example uses the generated manifest.

```bash
aws s3control create-job \
    --account-id {{111122223333}} \
    --manifest-generator '{
        "S3JobManifestGenerator": {
          "ExpectedBucketOwner": "{{111122223333}}",
          "SourceBucket": "arn:aws:s3:::{{amzn-s3-demo-source-bucket}}",
          "EnableManifestOutput": {{true}},
          "ManifestOutputLocation": {
            "ExpectedManifestBucketOwner": "{{111122223333}}",
            "Bucket": "arn:aws:s3:::{{amzn-s3-demo-manifest-bucket}}",
            "ManifestPrefix": "{{prefix}}",
            "ManifestFormat": "{{S3InventoryReport_CSV_20211130}}"
          },
          "Filter": {
            "CreatedAfter": "{{2023-09-01}}",
            "CreatedBefore": "{{2023-10-01}}",
            "KeyNameConstraint": {
              "MatchAnyPrefix": [
                "{{prefix}}"
              ],
              "MatchAnySuffix": [
                "{{suffix}}"
              ]
            },
            "ObjectSizeGreaterThanBytes": {{100}},
            "ObjectSizeLessThanBytes": {{200}},
            "MatchAnyStorageClass": [
              "STANDARD",
              "STANDARD_IA"
            ]
          }
        }
      }' \
    --operation '{"S3ComputeObjectChecksum":{"ChecksumAlgorithm":"{{CRC64NVME}}","ChecksumType":"{{FULL_OBJECT}}"}}' \
    --report '{"Bucket":"arn:aws:s3:::{{my-report-bucket}}","Format":"{{Report_CSV_20180820}}","Enabled":{{true}},"Prefix":"{{batch-op-reports}}/","ReportScope":"{{AllTasks}}","ExpectedBucketOwner":"{{111122223333}}"}' \
    --priority {{10}} \
    --role-arn arn:aws:iam::{{123456789012}}:role/{{S3BatchJobRole}} \
    --client-request-token {{6e023a7e-4820-4654-8c81-7247361aeb73}} \
    --description "{{Compute object checksums}}" \
    --region {{us-west-2}}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted from the official docs: the source `create-job` example passes both `--manifest` (a CSV manifest) and `--manifest-generator`; `CreateJob` accepts only one of `Manifest` or `ManifestGenerator`, so the `--manifest` line is removed (https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateJob.html).
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/checking-object-integrity-at-rest.html (retrieved 2026-12-02): the donor page shows the Compute checksum job with S3 Batch Operations that this page introduces.

## Related

- [Checking object integrity for data uploads in Amazon S3](./checking-object-integrity-upload.md)
- [Checking object integrity for data at rest in Amazon S3](./checking-object-integrity-at-rest.md)
- [Upload an object through multipart upload and verify its data integrity](./tutorial-s3-mpu-additional-checksums.md)
- [README](./README.md)
