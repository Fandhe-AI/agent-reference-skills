---
source: https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations.html
---

# Cloud Control API resource operations

## Signature / Usage

Use AWS Cloud Control API to do or other command verb construction create, read, update, remove, and list (-L) operations on resources in your AWS account.

Snippet taken from https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-create.html

```sh
$ aws cloudcontrol create-resource --type-name AWS::Logs::LogGroup \
    --desired-state '{"LogGroupName": "CloudApiLogGroup", "RetentionInDays":90}'
```

### Prerequisites for using resources with Cloud Control API

To provision a specific resource using Cloud Control API, that resource type must support Cloud Control API and be available for use in your AWS account.
- **Resources available for use in your AWS account**

  To be available for use in your account, public resource types must be activated, and private resource types must be registered. Supported AWS resource types are public and always activated. For more information, see [Using Cloud Control API resource types](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-types.html).
- **Resources that support Cloud Control API**

  For a list of AWS resource types that support Cloud Control API, see [Resource types that support Cloud Control API](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/supported-resources.html).

  Third-party resource types, both public and private, support Cloud Control API.

  For details about how to determine if a specific resource type supports Cloud Control API, see [Determining if a resource type supports Cloud Control API](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-types.html#resource-types-determine-support).

For information about using resource types, see [Using Cloud Control API resource types](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-types.html).

### Specifying credentials for Cloud Control API

As part of performing operations on AWS resources on your behalf, Cloud Control API must make calls to the underlying AWS services that actually provision those resources. To do so, Cloud Control API requires the necessary credentials to access those services. There are two ways for you to enable Cloud Control API to acquire those credentials:
- **User credentials**

  By default, Cloud Control API creates a temporary session using your AWS user credentials, and uses that to make any necessary calls to downstream AWS services. This session lasts up to 24 hours, after which any remaining calls to AWS by Cloud Control API will fail.
- **Service role credentials**

  You can also specify a service role for Cloud Control API to assume during a resource operation, when you make the resource request. Among other advantages, specifying a service role enables Cloud Control API to make calls to underlying AWS services for up to 36 hours.

  To use a service role, specify the `RoleArn` parameter of the resource operation request.

  Because the Cloud Control API actions are part of the CloudFormation service, the service role you specify is assumed by the CloudFormation service (`cloudformation.amazonaws.com`). For more information, see [CloudFormation service role](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-iam-servicerole.html) in the *AWS CloudFormation User Guide*.

The permissions required for each resource handler are defined in the `handlers` section of that resource type's schema. For more information about viewing the resource schema, see .[Viewing resource type schemas](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-types.html#resource-types-schemas) The `handlers` section is defined in the [resource type definition schema](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-schema.html#schema-properties-handlers).

### Ensuring resource operation requests are unique when using Cloud Control API

As a best practice, we strongly recommend you specify an idempotency token with create, delete, and update resource operation requests. Preferably, specify a token that will be unique for every request, such as an universally unique identifier (UUID). Such a token ensures requests can be disambiguated in cases where a request must be retried.

The `create-resource`, `delete-resource`, and `update-resource` operations all take a `client-token` parameter, which can be set to an idempotency token.

### Considerations when using Cloud Control API

We recommend that you take the following service behavior into account when performing resource operations using Cloud Control API:
- Cloud Control API performs each resource operation individually and independently of any other resource operations.
- A single resource operation request to Cloud Control API might actually consist of multiple calls to the underlying service that provisions the resource. Because of this, a resource request might fail when only partially completed, resulting in only some of the requested changes being applied to the resource.
- If a resource operation fails at any point, Cloud Control API doesn't roll back the resource to its previous state.
- You can only perform one resource operation at a time on a given resource using Cloud Control API. However, the resource can still be operated on directly, through the underlying service that provisioned it. We strongly recommend against this approach because it may lead to unpredictable behavior.

## Notes

- Source: https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations.html (Markdown twin https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations.md; retrieved 2026-12-02; guide Document history latest entry 2025-12-16)
- Snippet taken from https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-operations-create.html (retrieved 2026-12-02): the source page has no code; the `create-resource` command on that page is an example of the operations this page describes (desired state, `client-token`, `RoleArn`) and this page links to it.
- Omitted: the Topics link list (links to pages in this category and to later pages of the guide).
- Caution: the first sentence is reproduced verbatim from the source, which appears garbled ("to do or other command verb construction ...").

## Related

- [cloud-control](./README.md)
- [Creating a resource with AWS Cloud Control API](./resource-operations-create.md)
- [Updating a resource with AWS Cloud Control API](./resource-operations-update.md)
- [Deleting a resource with AWS Cloud Control API](./resource-operations-delete.md)
- [Using Cloud Control API resource types](./resource-types.md)
- [Getting started with Cloud Control API](./getting-started.md)
