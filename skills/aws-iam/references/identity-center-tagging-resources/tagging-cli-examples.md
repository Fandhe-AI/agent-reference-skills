---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/tagging-cli-examples.html
---

# AWS CLI examples

## Signature / Usage

The AWS CLI provides commands that you can use to manage the tags that you assign to your permission set.

### Assigning tags

Use the following commands to assign tags to your permission set.

**Example `tag-resource` Command for a permission set**
Assign tags to a permission set by using [`tag-resource`](https://docs.aws.amazon.com/cli/latest/reference/sso-admin/tag-resource.html) within the `sso` set of commands:

Adapted (not in the official docs): `--tags` takes a list of structures with `Key` and `Value`, so `Stage=Test` is written as `Key=Stage,Value=Test`.

```
$ aws sso-admin tag-resource \
> --instance-arn {{sso-instance-arn}} \
> --resource-arn {{sso-resource-arn}} \
> --tags {{Key=Stage,Value=Test}}
```
This command includes the following parameters:
- `instance-arn` – The Amazon Resource Name (ARN) of the IAM Identity Center instance under which the operation will run.
- `resource-arn` – The ARN of the resource with the tags to be listed.
- `tags` – The key-value pairs of the tags.
To assign multiple tags at once, specify them in a comma-separated list:

Adapted (not in the official docs): `--tags` takes a list of structures with `Key` and `Value`; multiple tags are written as space-separated `Key=...,Value=...` entries.

```
$ aws sso-admin tag-resource \
> --instance-arn {{sso-instance-arn}} \
> --resource-arn {{sso-resource-arn}} \
> --tags {{Key=Stage,Value=Test Key=CostCenter,Value=80432 Key=Owner,Value=SysEng}}
```

### Viewing tags

Use the following commands to view the tags that you have assigned to your permission set.

**Example `list-tags-for-resource` Command for a permission set**
View the tags that are assigned to a permission set by using [`list-tags-for-resource`](https://docs.aws.amazon.com/cli/latest/reference/sso-admin/list-tags-for-resource.html) within the `sso` set of commands:

```
$ aws sso-admin list-tags-for-resource --resource-arn {{sso-resource-arn}}
```

### Removing tags

Use the following commands to remove tags from a permission set.

**Example `untag-resource` Command for a permission set**
Remove tags from a permission set by using [`untag-resource`](https://docs.aws.amazon.com/cli/latest/reference/sso-admin/untag-resource.html) within the `sso` set of commands:

```
$ aws sso-admin untag-resource \
> --instance-arn {{sso-instance-arn}} \
> --resource-arn {{sso-resource-arn}} \
> --tag-keys {{Stage CostCenter Owner}}
```
For the `--tag-keys` parameter, specify one or more tag keys, and do not include the tag values.

### Applying tags when you create a permission set

Use the following commands to assign tags at the moment you create a permission set.

**Example `create-permission-set` Command with tags**
When you create a permission set by using the [`create-permission-set`](https://docs.aws.amazon.com/cli/latest/reference/sso-admin/create-permission-set.html) command, you can specify tags with the `--tags` parameter:

Adapted (not in the official docs): `--tags` takes a list of structures with `Key` and `Value`; multiple tags are written as space-separated `Key=...,Value=...` entries.

```
$ aws sso-admin create-permission-set \
> --instance-arn {{sso-instance-arn}} \
> --name {{permission=set-name}} \
> --tags {{Key=Stage,Value=Test Key=CostCenter,Value=80432 Key=Owner,Value=SysEng}}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/tagging-cli-examples.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/tagging-cli-examples.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Adapted from the official docs: the `--tags` arguments use `Key=<key>,Value=<value>` (multiple tags separated by spaces) instead of `<key>=<value>` forms, because the AWS CLI `--tags` parameter takes `Key` and `Value` structures (the `Tag` type requires both).

## Related

- [identity-center-tagging-resources](./README.md)
- [Manage tags by using the IAM Identity Center console](./tagging-console.md)
- [Troubleshooting IAM Identity Center issues](./troubleshooting.md)
