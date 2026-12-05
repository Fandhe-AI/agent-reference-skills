---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/cmk-related-errors.html
---

# Troubleshoot customer managed keys in AWS IAM Identity Center

## Signature / Usage

This topic describes common customer managed key related errors you might encounter when using AWS IAM Identity Center and provides troubleshooting steps to resolve them.

### Access Denied: KMS Decrypt Permission Issue

**Error:** "User xxxxxxx is not authorized to perform: kms:Decrypt on the resource associated with this ciphertext because no identity-based policy allows the kms:Decrypt action"

The user or IAM principal lacks the required `kms:Decrypt` permission in either their IAM policy or KMS key policy.

**Troubleshooting with AWS CloudTrail:**

1. Look for `kms.amazonaws.com` events in CloudTrail

1. Search for event name `Decrypt`

1. Review the `errorCode` and `errorMessage` fields

1. Check `userIdentity` to confirm which principal attempted the operation

To resolve this issue, grant the user or IAM principal `kms:Decrypt` access permissions in their IAM policy and KMS key policy. For more information, see [Implementing customer managed KMS keys in AWS IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-customer-managed-keys.html).

### AWS managed application login failures with a customer managed key enabled in IAM Identity Center

If no Identity Center users can log into AWS managed applications and you have a customer managed key enabled in your IAM Identity Center instance, verify that the KMS key policy grants the AWS managed applications permissions to use the customer managed key. For more information, see [Baseline KMS key policy](https://docs.aws.amazon.com/singlesignon/latest/userguide/baseline-KMS-key-policy.html).

### AWS managed application installation and/or user assignment failures with a customer managed key enabled in IAM Identity Center

**Error:** "User xxxxxxx is not authorized to perform: kms:Decrypt on the resource associated with this ciphertext because no identity-based policy allows the kms:Decrypt action"

The user or IAM principal lacks the required `kms:Decrypt` permission in either their IAM policy or KMS key policy.

**Troubleshooting with CloudTrail:**

1. Search for event name `Decrypt`

1. Review the `errorCode` and `errorMessage` fields

1. Check `userIdentity` to confirm which principal attempted the operation

To resolve this issue, grant the user or IAM principal `kms:Decrypt` access permissions in their IAM policy and KMS key policy. For more information, see [Implementing customer managed KMS keys in AWS IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-customer-managed-keys.html).

### KMS Permissions Issue: Configuring Customer Managed Key with AWS IAM Identity Center

The user or IAM principal lacks one or more required KMS permissions (`kms:Decrypt`, `kms:Encrypt`, `kms:GenerateDataKey`, `kms:DescribeKey`) when enabling customer managed key.

**Troubleshooting with CloudTrail:**

1. Search for `Decrypt`, `Encrypt`, `GenerateDataKey`, or `DescribeKey` events

1. Review the `errorCode` and `errorMessage` fields

1. Check `userIdentity` to confirm which principal attempted the operation

To resolve this issue, grant all required KMS permissions to the user or IAM principal in their identity-based policy or KMS key policy. For more information, see [Implementing customer managed KMS keys in AWS IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-customer-managed-keys.html).

### AWS access portal login failures with a customer managed key enabled in IAM Identity Center

**Error:** "ERROR Code: 0001 - IdentityCenter service access is blocked. Reach out to your IdentityCenter admin for further steps."

If users cannot log in to the AWS access portal and you have a customer managed key enabled in your IAM Identity Center instance, verify that the KMS key policy grants the necessary permissions to Identity Center and Identity Store. For more information, see [Baseline KMS key policy](https://docs.aws.amazon.com/singlesignon/latest/userguide/baseline-KMS-key-policy.html).

### Troubleshoot multi-Region setup in AWS IAM Identity Center

This topic describes common multi-Region setup related errors you might encounter when using AWS IAM Identity Center and provides troubleshooting steps to resolve them.

##### The Region I want to replicate my IAM Identity Center instance to is not available in the IAM Identity Center console

You must first create a replica key for your customer managed key in the Region you want to replicate your IAM Identity Center instance to. Once the replica key is created, you will see the Region in the list of Regions available for replications. For more information, see [Step 1: Create a replica key in the additional Region](https://docs.aws.amazon.com/singlesignon/latest/userguide/replicate-to-additional-region.html#replicate-kms-key).

##### AWS managed application sign-in failures in an additional Region

If no IAM Identity Center users can sign into AWS managed applications in an additional Region after you added the Region in IAM Identity Center, confirm that you configured the additional Region's Assertion Consumer Service (ACS) URL in the external identity provider as described in [Step 3 (external identity providers only): Update external IdP setup](https://docs.aws.amazon.com/singlesignon/latest/userguide/replicate-to-additional-region.html#update-external-idp-setup). Also, confirm your users have connectivity to the Region.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/encryption-at-rest.html

```
"encryptionContext": {
    "tenant-key-id": "ssoins-1234567890abcdef",
    "aws:sso:instance-arn": "arn:aws:sso:::instance/ssoins-1234567890abcdef"
}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/cmk-related-errors.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/cmk-related-errors.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-related-errors.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-related-errors.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Troubleshoot multi-Region setup in AWS IAM Identity Center" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/encryption-at-rest.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed block is an example encryption context that appears in AWS KMS API operations invoked by IAM Identity Center, which relates to the KMS errors troubleshot in this page.

## Related

- [identity-center-tagging-resources](./README.md)
- [Troubleshooting IAM Identity Center issues](./troubleshooting.md)
