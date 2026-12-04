---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_iam-s3.html
---

# Troubleshoot IAM and Amazon S3

## Signature / Usage

Use the information here to help you troubleshoot and fix issues that you might encounter when working with Amazon S3 and IAM.

### How do I grant anonymous access to an Amazon S3 bucket?

You use an Amazon S3 bucket policy that specifies a wildcard (\*) in the `principal` element, which means anyone can access the bucket. With anonymous access, anyone (including users without an AWS account) will be able to access the bucket. For a sample policy, see [Example Cases for Amazon S3 Bucket Policies](https://docs.aws.amazon.com/AmazonS3/latest/dev/AccessPolicyLanguage_UseCases_s3_a.html) in the *Amazon Simple Storage Service User Guide*.

### I'm signed in as an AWS account root user. Why can't I access an Amazon S3 bucket under my account?

A bucket policy that does not specify the root user as a principal does not by itself deny the root user access to that bucket. Diagnose the cause instead:

1. For the root user: look for an explicit `Deny` in the bucket policy (including `NotPrincipal` and condition keys such as `aws:SourceVpce` or `aws:PrincipalArn`) and in organization SCPs. Fix or narrow the Deny statement itself; adding an Allow does not override an explicit `Deny`.
2. For other IAM principals (IAM users, roles) in the same account: they are not allowed merely because the bucket policy omits them. They need an Allow from an identity-based policy, or from a bucket policy that names the principal. Also check permissions boundaries, session policies, and SCPs.
3. Add an Allow for the account principal only when you intend to delegate access control for that bucket to the account's IAM policies. The principal below is the whole account, not only the root user.

```json
"Principal": { "AWS": "arn:aws:iam::{{123456789012}}:root" }
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_iam-s3.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_iam-s3.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Corrected from the official docs: the source says "In some cases, you might have an IAM user with full access to IAM and Amazon S3. If the IAM user assigns a bucket policy to an Amazon S3 bucket and doesn't specify the root user as a principal, the root user is denied access to that bucket. However, as the root user, you can still access the bucket. To do that, modify the bucket policy to allow root user access from the Amazon S3 console or the AWS CLI. Use the following principal, replacing {{123456789012}} with the ID of the AWS account."; https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html (retrieved 2026-12-04) states that the root user "has complete access to all AWS services and resources in the account", https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html (retrieved 2026-12-04) states that "If an action is allowed by an identity-based policy, a resource-based policy, or both, then AWS allows the action. An explicit deny in either of these policies overrides the allow.", and https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html (retrieved 2026-12-04) states that "Using the account ARN in the `Principal` element does not limit permissions to only the root user of the account." The paragraph is replaced with a diagnosis that separates an explicit `Deny` from a missing Allow; the `Principal` example is kept verbatim.
- Caution: an anonymous-access bucket policy (wildcard principal) lets anyone, including people without an AWS account, access the bucket; avoid it or narrow it with conditions in real use.
- Distance: this page covers the IAM side of access to Amazon S3; Amazon S3 storage itself is covered by the `aws-s3` skill, and storage on other platforms by `cloudflare-storage` (R2), `gcp-storage` and `supabase` (Storage).

## Related

- [README](./README.md)
- [Troubleshoot IAM and Amazon EC2](./troubleshoot-iam-ec2.md)
- [Troubleshoot SAML federation with IAM](./troubleshoot-saml.md)
