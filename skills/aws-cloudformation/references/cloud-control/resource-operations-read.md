---
source: https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-read.html
---

# Reading a resource with AWS Cloud Control API

## Signature / Usage

Using a resource's primary identifier, you can call the `get-resource` command to retrieve detailed information about the resource. For information about retrieving a resource's primary identifier, see [Identifying resources with AWS Cloud Control API](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-identifier.html).

The information returned by `get-resource` includes the resource's schema, which details the current state of the resource, including property values, supported events, and necessary permissions. For more information, see [Viewing resource type schemas](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-types.html#resource-types-schemas).

The following example returns the current state of an `AWS::Logs::LogGroup` resource named `LogGroupResourceExample`. For `AWS::Logs::LogGroup` resources, the name of a log group is its primary identifier.

```bash
$ aws cloudcontrol get-resource --type-name AWS::Logs::LogGroup --identifier LogGroupResourceExample
```

## Notes

- Source: https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-read.html (Markdown twin https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-read.md; retrieved 2026-12-02; guide Document history latest entry 2025-12-16)
- Source inconsistency: the source says "The information returned by `get-resource` includes the resource's schema"; the GetResource operation returns `TypeName` and `ResourceDescription` (`Identifier` and `Properties`), not the resource type schema (see the aws-cloudformation API reference page references/api/cloudcontrol/operations-1.md, Smithy model aws/api-models-aws commit 5f67801665323ce243c208079783ed895324e99a). The text is kept as in the source; use the linked resource-types page to view the schema.

## Related

- [cloud-control](./README.md)
- [Discovering resources with AWS Cloud Control API](./resource-operations-list.md)
- [Identifying resources with AWS Cloud Control API](./resource-identifier.md)
- [Updating a resource with AWS Cloud Control API](./resource-operations-update.md)
