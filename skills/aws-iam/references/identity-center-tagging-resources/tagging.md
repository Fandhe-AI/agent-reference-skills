---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/tagging.html
---

# Tagging AWS IAM Identity Center resources

## Signature / Usage

A *tag* is a custom attribute label that you add to an AWS resource to make it easier to identify, organize, and search for resources. Each tag has two parts:
- A *tag key* (for example, `CostCenter`, `Environment`, or `Project`). Tag keys can be up to 128 characters in length and are case sensitive.
- A *tag value* (for example, `111122223333` or `Production`). Tag values can be up to 256 characters in length, and like tag keys, are case sensitive. You can set the value of a tag to an empty string, but you cannot set the value of a tag to null. Omitting the tag value is the same as using an empty string.

Tags help you identify and organize your AWS resources. Many AWS services support tagging, so you can assign the same tag to resources from different services to indicate that the resources are related. For example, you can assign the same tag to a specific permission set in your instance of IAM Identity Center. For more information about tagging strategies, see [Tagging AWS Resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the *AWS General Reference Guide* and [Tagging Best Practices](https://docs.aws.amazon.com/whitepapers/latest/tagging-best-practices/tagging-best-practices.html).

In addition to identifying, organizing, and tracking your AWS resources with tags, you can use tags in IAM policies to help control who can view and interact with your resources. To learn more about using tags to control access, see [Controlling access to AWS resources using tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html) in the *IAM User Guide*. For example, you can allow a user to update an IAM Identity Center permission set, but only if the IAM Identity Center permission set has an `owner` tag with a value of that user's name.

You can apply tags to permission sets only. You cannot apply tags to the corresponding roles that IAM Identity Center creates in AWS accounts. You can use the IAM Identity Center console, AWS CLI or the IAM Identity Center APIs to add, edit, or delete tags for a permission set.

The following sections provide more information about tags for IAM Identity Center.

### Tag restrictions

The following basic restrictions apply to tags on IAM Identity Center resources:
- The maximum number of tags that you can assign to a resource is 50.
- The maximum key length is 128 Unicode characters.
- The maximum value length is 256 Unicode characters.
- Valid characters for a tag key and value are:

  a-z, A-Z, 0-9, space, and the following characters: \_ . : / = \+ - and @
- Keys and values are case sensitive.
- Don't use `aws:` as a prefix for keys; it is reserved for AWS use

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/tagging-cli-examples.html

Adapted (not in the official docs): `--tags` takes a list of structures with `Key` and `Value`, so `Stage=Test` is written as `Key=Stage,Value=Test`.

```
$ aws sso-admin tag-resource \
> --instance-arn {{sso-instance-arn}} \
> --resource-arn {{sso-resource-arn}} \
> --tags {{Key=Stage,Value=Test}}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/tagging.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/tagging.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/tagging-cli-examples.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed block is an `aws sso-admin tag-resource` command that assigns a tag to a permission set, which relates to this page.
- Source inconsistency: the source says "You can apply tags to permission sets only."; the page https://docs.aws.amazon.com/singlesignon/latest/userguide/tagging-console.html (retrieved 2026-12-02) describes managing tags "associated with your instance or permission sets" and includes a procedure "To manage tags for an instance of IAM Identity Center".
- Adapted from the official docs: the `--tags` argument is changed from `Stage=Test` to `Key=Stage,Value=Test` because the AWS CLI `--tags` parameter takes `Key` and `Value` structures (the `Tag` type requires both).

## Related

- [identity-center-tagging-resources](./README.md)
- [Considerations for customer managed KMS keys and advanced KMS key policies](./considerations-for-customer-managed-kms-keys-advanced.md)
- [Manage tags by using the IAM Identity Center console](./tagging-console.md)
