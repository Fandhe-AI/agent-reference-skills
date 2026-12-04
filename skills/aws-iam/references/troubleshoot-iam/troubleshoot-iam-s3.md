---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_iam-s3.html
---

# Troubleshoot IAM and Amazon S3

## Signature / Usage

Use the information here to help you troubleshoot and fix issues that you might encounter when working with Amazon S3 and IAM.

### How do I grant anonymous access to an Amazon S3 bucket?

You use an Amazon S3 bucket policy that specifies a wildcard (\*) in the `principal` element, which means anyone can access the bucket. With anonymous access, anyone (including users without an AWS account) will be able to access the bucket. For a sample policy, see [Example Cases for Amazon S3 Bucket Policies](https://docs.aws.amazon.com/AmazonS3/latest/dev/AccessPolicyLanguage_UseCases_s3_a.html) in the *Amazon Simple Storage Service User Guide*.

### I'm signed in as an AWS account root user. Why can't I access an Amazon S3 bucket under my account?

Adapted (not in the official docs): the official text says the root user is denied when a bucket policy omits it as a principal and recommends adding it. Do not treat adding an Allow as the fix. The account's root user is not denied by the lack of an Allow in a bucket policy, and an explicit `Deny` is never overridden by an Allow. Diagnose the cause instead:

1. For the root user: look for an explicit `Deny` in the bucket policy (including `NotPrincipal` and condition keys such as `aws:SourceVpce` or `aws:PrincipalArn`), bucket-level Block Public Access / access point settings, and organization SCPs. Fix or narrow the Deny statement itself.
2. For other IAM principals (IAM users, roles) in the same account: they are not allowed merely because the bucket policy omits them. They need an Allow from an identity-based policy, or from a bucket policy that names the principal. Also check permissions boundaries, session policies, and SCPs.
3. Add an Allow for the account principal only when you intend to delegate access control for that bucket to the account's IAM policies. The principal below is the whole account, not only the root user.

```json
"Principal": { "AWS": "arn:aws:iam::{{123456789012}}:root" }
```

## Notes

- Corrected: the official text says a root user is denied when the bucket policy does not name it and suggests adding it. A missing Allow alone is an implicit deny that the account's own IAM permissions can still satisfy, and an Allow never overrides an explicit `Deny`; diagnose the Deny, SCP, boundary, and Block Public Access settings first. The principal `arn:aws:iam::<account>:root` denotes the whole account; using it delegates access control to that account's IAM policies (https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html, retrieved 2026-12-04).
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_iam-s3.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_iam-s3.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: an anonymous-access bucket policy (wildcard principal) lets anyone, including people without an AWS account, access the bucket; avoid it or narrow it with conditions in real use.
- Distance: this page covers the IAM side of access to Amazon S3; Amazon S3 storage itself is covered by the `aws-s3` skill, and storage on other platforms by `cloudflare-storage` (R2), `gcp-storage` and `supabase` (Storage).

## Related

- [README](./README.md)
- [Troubleshoot IAM and Amazon EC2](./troubleshoot-iam-ec2.md)
- [Troubleshoot SAML federation with IAM](./troubleshoot-saml.md)
