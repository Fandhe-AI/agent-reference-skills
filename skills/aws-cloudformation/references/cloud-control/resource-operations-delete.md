---
source: https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-delete.html
---

# Deleting a resource with AWS Cloud Control API

## Signature / Usage

Use the `delete-resource` command to delete an existing resource. You can delete the resource whether or not the resource was originally provisioned using Cloud Control API.

> [!IMPORTANT]
> We strongly advise against using Cloud Control API to delete resources that are under active management by other services. Doing so can lead to unexpected results. For example, don't use Cloud Control API to delete resources that are currently part of an CloudFormation stack.

To update an existing resource, you must specify the resource's identifier. For more information about finding a resource's identifier, see [Using a resource's primary identifier](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-identifier.html#resource-identifier-using).

The follow example deletes an [`AWS::Logs::LogGroup`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-logs-loggroup.html) resource with the name of `CloudControlApiLogGroup`.

```bash
$ aws cloudcontrol delete-resource \
    --type-name AWS::Logs::LogGroup --identifier CloudControlApiLogGroup
```

### Tracking the progress of a delete resource request

The `delete-resource` command returns a `ProgressEvent` object that you can use to track the current status of your resource operation request. For more information, see [Tracking the progress of resource operation requests](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-manage-requests.html#resource-operations-manage-requests-track).

## Notes

- Source: https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-delete.html (Markdown twin https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-delete.md; retrieved 2026-12-02; guide Document history latest entry 2025-12-16)
- The example command deletes the CloudControlApiLogGroup log group.
- Caution: on this delete page the source says "To update an existing resource, you must specify the resource's identifier."; the DeleteResource operation also requires `Identifier` (see the aws-cloudformation API reference page references/api/cloudcontrol/operations-1.md, Smithy model aws/api-models-aws commit 5f67801665323ce243c208079783ed895324e99a).

## Related

- [cloud-control](./README.md)
- [Cloud Control API resource operations](./resource-operations.md)
- [Creating a resource with AWS Cloud Control API](./resource-operations-create.md)
- [Updating a resource with AWS Cloud Control API](./resource-operations-update.md)
