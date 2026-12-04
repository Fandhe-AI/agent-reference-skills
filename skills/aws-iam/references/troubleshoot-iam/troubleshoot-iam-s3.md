---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_iam-s3.html
---

# Troubleshoot IAM and Amazon S3

## Signature / Usage

Use the information here to help you troubleshoot and fix issues that you might encounter when working with Amazon S3 and IAM.

### How do I grant anonymous access to an Amazon S3 bucket?

You use an Amazon S3 bucket policy that specifies a wildcard (\*) in the `principal` element, which means anyone can access the bucket. With anonymous access, anyone (including users without an AWS account) will be able to access the bucket. For a sample policy, see [Example Cases for Amazon S3 Bucket Policies](https://docs.aws.amazon.com/AmazonS3/latest/dev/AccessPolicyLanguage_UseCases_s3_a.html) in the *Amazon Simple Storage Service User Guide*.

### I'm signed in as an AWS account root user. Why can't I access an Amazon S3 bucket under my account?

In some cases, you might have an IAM user with full access to IAM and Amazon S3. If the IAM user assigns a bucket policy to an Amazon S3 bucket and doesn't specify the root user as a principal, the root user is denied access to that bucket. However, as the root user, you can still access the bucket. To do that, modify the bucket policy to allow root user access from the Amazon S3 console or the AWS CLI. Use the following principal, replacing {{123456789012}} with the ID of the AWS account.

Adapted (not in the official docs): check the cause of the denial first. A missing Allow alone does not deny an account's own principals, so look for an explicit `Deny` in the bucket policy and fix or remove that Deny; adding an Allow for the principal below does not override an explicit Deny. The principal below is the account principal, not root only.

```json
"Principal": { "AWS": "arn:aws:iam::{{123456789012}}:root" }
```

## Notes

- Corrected: an Allow cannot resolve a denial caused by an explicit `Deny`; the fix is to review and amend that Deny statement (and the SCPs / boundaries that may also apply). The principal `arn:aws:iam::<account>:root` denotes the whole account, not only the root user; using it in a bucket policy delegates access control to that account's IAM policies. A missing Allow for root is only an implicit deny (the account's own IAM permissions can still grant access), whereas an explicit `Deny` in the bucket policy is not overridden by any Allow (https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html, retrieved 2026-12-04).
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_iam-s3.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_iam-s3.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: an anonymous-access bucket policy (wildcard principal) lets anyone, including people without an AWS account, access the bucket; avoid it or narrow it with conditions in real use.
- Distance: this page covers the IAM side of access to Amazon S3; Amazon S3 storage itself is covered by the `aws-s3` skill, and storage on other platforms by `cloudflare-storage` (R2), `gcp-storage` and `supabase` (Storage).

## Related

- [README](./README.md)
- [Troubleshoot IAM and Amazon EC2](./troubleshoot-iam-ec2.md)
- [Troubleshoot SAML federation with IAM](./troubleshoot-saml.md)
