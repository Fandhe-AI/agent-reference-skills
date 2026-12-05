---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/tagging-console.html
---

# Manage tags by using the IAM Identity Center console

## Signature / Usage

You can use the IAM Identity Center console to add, edit, and remove tags that are associated with your instance or permission sets.

**To manage permission sets tags for an IAM Identity Center console**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Permission sets**.

1. Choose the name of the permission set that has the tags you want to manage.

1. On the **Permissions** tab, under **Tags**, do one of the following, and then proceed to the next step:

   1. If tags are already assigned for this permission set, choose **Edit tags**.

   1. If no tags are assigned to this permission set, choose **Add tags**.

1. For each new tag, type the values in the **Key** and **Value (optional)** columns. When you are finished, choose **Save changes.**

To remove a tag, choose the **X** in the **Remove** column next to the tag that you want to remove.

**To manage tags for an instance of IAM Identity Center**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Settings**.

1. Choose the **Tags** tab.

1. For each tag, type the values in the **Key** and **Value (optional)** fields. When you are finished, choose the **Add new tag** button.

To remove a tag, choose the **Remove** button next to the tag that you want to remove.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/tagging-cli-examples.html

Adapted (not in the official docs): `--tags` takes a list of structures with `Key` and `Value`, so `Stage=Test` is written as `Key=Stage,Value=Test`.

```
$ aws sso-admin tag-resource \
> --instance-arn {{sso-instance-arn}} \
> --resource-arn {{sso-resource-arn}} \
> --tags {{Key=Stage,Value=Test}}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/tagging-console.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/tagging-console.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/tagging-cli-examples.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed block is an `aws sso-admin tag-resource` command that assigns a tag to a permission set, which is the AWS CLI counterpart of the console steps in this page.
- Source inconsistency: the source says "add, edit, and remove tags that are associated with your instance or permission sets"; the page https://docs.aws.amazon.com/singlesignon/latest/userguide/tagging.html (retrieved 2026-12-02) states that "You can apply tags to permission sets only."
- Adapted from the official docs: the `--tags` argument is changed from `Stage=Test` to `Key=Stage,Value=Test` because the AWS CLI `--tags` parameter takes `Key` and `Value` structures (the `Tag` type requires both).

## Related

- [identity-center-tagging-resources](./README.md)
- [Tagging AWS IAM Identity Center resources](./tagging.md)
- [AWS CLI examples](./tagging-cli-examples.md)
