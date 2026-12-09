---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingMFADelete.html
---

# Deleting an object from an MFA delete-enabled bucket

## Signature / Usage

When you configure MFA delete, only the root user can permanently delete object versions or change the versioning configuration on your S3 bucket. You must use an MFA device to authenticate the root user to perform the delete action.

If a bucket's versioning configuration is MFA delete enabled, the bucket owner must include the `x-amz-mfa` request header in requests to permanently delete an object version or change the versioning state of the bucket. Requests that include `x-amz-mfa` must use HTTPS.

The header's value is the concatenation of your authentication device's serial number, a space, and the authentication code displayed on it. If you don't include this request header, the request fails.

When using the AWS CLI include the same information as the value of the `mfa` parameter.

For more information about authentication devices, see [Multi-factor Authentication](https://aws.amazon.com/iam/details/mfa/).

For more information about enabling MFA delete, see [Configuring MFA delete](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiFactorAuthenticationDelete.html).

> [!NOTE]
> Deleting an object in a versioning-enabled bucket that is MFA delete enabled is not available through the AWS Management Console.

### Using the AWS CLI

To delete an object in a versioning-enabled bucket that is MFA delete enabled, use the following command. When you use the following example command, replace the `{{user input placeholders}}` with your own information.

```bash,sh,zsh
 aws s3api delete-object --bucket {{{{amzn-s3-demo-bucket}}}} --key {{OBJECT-KEY}} --version-id {{"VERSION ID"}} --mfa "{{MFA_DEVICE_SERIAL_NUMBER}} {{MFA_DEVICE_CODE}}"						
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingMFADelete.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingMFADelete.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the "Using the REST API" section (the introduction and the `DELETE` request example), because the request line of the example ends with `HTTPS/1.1` instead of `HTTP/1.1`; fixing it would need a request line that the source does not show. The `x-amz-mfa` header requirement is described above and the AWS CLI example remains.
- The source marks user input placeholders with `{{...}}` (and `{{{{...}}}}` where the value sits inside another placeholder); they are kept verbatim.
- Caution: the AWS CLI example permanently deletes the object version named by `--version-id`; the request fails without the `--mfa` value.
- Distance: this page is about deleting objects from an MFA delete-enabled Amazon S3 bucket; for Cloudflare R2 see cloudflare-storage, for Google Cloud Storage see gcp-storage, and for Supabase Storage see supabase.

## Related

- [data-protection](./README.md)
- [Retaining multiple versions of objects with S3 Versioning](./versioning.md)
- [Configuring MFA delete](./multifactorauthenticationdelete.md)
- [Deleting object versions from a versioning-enabled bucket](./deletingobjectversions.md)
