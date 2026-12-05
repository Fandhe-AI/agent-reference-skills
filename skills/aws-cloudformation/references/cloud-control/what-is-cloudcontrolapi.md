---
source: https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/what-is-cloudcontrolapi.html
---

# What is AWS Cloud Control API?

## Signature / Usage

Use AWS Cloud Control API to create, read, update, delete, and list (CRUD-L) your cloud resources that belong to AWS and third-party services. With the Cloud Control API standardized set of application programming interfaces (APIs), you can perform CRUD-L operations on any supported resources in your AWS account. Using Cloud Control API, you won't have to generate code or scripts specific to each individual service responsible for those resources.

Snippet taken from https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/getting-started.html

```bash
$ aws cloudcontrol create-resource --type-name AWS::Logs::LogGroup \
    --desired-state '{"LogGroupName": "CloudControlExample","RetentionInDays":90}'
```

### Features of Cloud Control API

Cloud Control API provides you with consistent control over the resources in your AWS account by offering a standardized way of accessing and provisioning those resources. It provides a uniform programmatic interface for making calls directly to the various resource types available in your AWS account, without having to be familiarized with the APIs of the underlying web services.

### Related services

Similar to Cloud Control API, AWS CloudFormation also uses resource types to call underlying web services APIs to provision those resources when you place such a request in your account. However, CloudFormation focuses on providing resource management, by treating infrastructure as code. Using CloudFormation, you can author declarative templates that include multiple resources and their dependencies, and then provision those resources as a *stack*. A stack is a single unit that you then manage through CloudFormation. You can also centrally manage and provision stacks across multiple AWS accounts and AWS Regions. To be managed through CloudFormation, a resource must be created as part of a stack or imported into a stack. For more information, see the *[AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html)*.

### How Cloud Control API works

Cloud Control API provides you with centralized control over the resources in your AWS account and a consistent way of accessing and provisioning those resources. It provides a uniform programmatic interface for making calls directly to the various resource types available in your AWS account.

A *resource type* represents an artifact that can be provisioned through a web service: an Amazon Elastic Compute Cloud (Amazon EC2) instance, an Amazon Relational Database Service (Amazon RDS) database instance, an AWS Identity and Access Management (IAM) policy, or even an entire web application. Each resource type uses a standardized syntax to support some or all the following lifecycle events: create, read, update, delete, and list (CRUD-L). You can directly invoke these CRUD-L event handlers using Cloud Control API as a consistent set of APIs.

Amazon has published several hundred resource types representing offerings across AWS web services. Now, third-party publishers can make their own resource types available for use as well. Any resource type developed using the [AWS CloudFormation CLI](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/what-is-cloudformation-cli.html) open-source tool is automatically supported by Cloud Control API.

Each resource type is defined by its *resource type schema*. This document is compliant with the [JSON schema](https://json-schema.org/) open standard, and includes:
- A complete list of each resource property and its associated metadata, including whether the property is required, data type, and value constraints.
- The CRUD-L events that the resource type supports, and the permissions necessary for Cloud Control API to invoke each supported event handler.

When you create or update a resource, you specify JSON that represents the properties and property values you want to set for the resource. Cloud Control API handles the actual calls to the underlying web services to perform the requested changes. For read requests, Cloud Control API returns JSON that represents the current state of the specified resource. For list requests, Cloud Control API returns either the resource identifier or JSON that represents the current state of the specified resources.

You can use Cloud Control API to perform operations on existing resources, even if those resources weren't created using Cloud Control API. For example, you could use Cloud Control API to return property information about each AWS Lambda function in your AWS account.

For a brief tutorial on how to use Cloud Control API to perform resource operations, see [Getting started with Cloud Control API](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/getting-started.html).

For more information about resource types and how to use them with Cloud Control API, see [Using Cloud Control API resource types](https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/resource-types.html).

## Options / Props

### Accessing Cloud Control API

Cloud Control API provides API operations for generating create, read, update, delete, and list (CRUD-L) resource requests in addition to tracking and managing those requests. You use the AWS Command Line Interface (AWS CLI) for Cloud Control API operations.

The following table shows the Cloud Control API operations you can use to generate CRUD-L resource requests.

| API operation | AWS CLI command |
| --- | --- |
| [CreateResource](https://docs.aws.amazon.com/cloudcontrolapi/latest/APIReference/API_CreateResource.html) | [`create-resource`](https://docs.aws.amazon.com/cli/latest/reference/cloudcontrol/create-resource.html) |
| [DeleteResource](https://docs.aws.amazon.com/cloudcontrolapi/latest/APIReference/API_DeleteResource.html) | [`delete-resource`](https://docs.aws.amazon.com/cli/latest/reference/cloudcontrol/delete-resource.html) |
| [GetResource](https://docs.aws.amazon.com/cloudcontrolapi/latest/APIReference/API_GetResource.html) | [`get-resource`](https://docs.aws.amazon.com/cli/latest/reference/cloudcontrol/get-resource.html) |
| [ListResources](https://docs.aws.amazon.com/cloudcontrolapi/latest/APIReference/API_ListResources.html) | [`list-resources`](https://docs.aws.amazon.com/cli/latest/reference/cloudcontrol/list-resources.html) |
| [UpdateResource](https://docs.aws.amazon.com/cloudcontrolapi/latest/APIReference/API_UpdateResource.html) | [`update-resource`](https://docs.aws.amazon.com/cli/latest/reference/cloudcontrol/update-resource.html) |

The following table shows the Cloud Control API operations that you can use to track and manage resource requests while they're in process.

| API operation | AWS CLI command |
| --- | --- |
| [CancelResourceRequest](https://docs.aws.amazon.com/cloudcontrolapi/latest/APIReference/API_CancelResourceRequest.html) | [`cancel-resource-request`](https://docs.aws.amazon.com/cli/latest/reference/cloudcontrol/cancel-resource-request.html) |
| [GetResourceRequestStatus](https://docs.aws.amazon.com/cloudcontrolapi/latest/APIReference/API_GetResourceRequestStatus.html) | [`get-resource-request-status`](https://docs.aws.amazon.com/cli/latest/reference/cloudcontrol/get-resource-request-status.html) |
| [ListResourceRequests](https://docs.aws.amazon.com/cloudcontrolapi/latest/APIReference/API_ListResourceRequests.html) | [`list-resource-requests`](https://docs.aws.amazon.com/cli/latest/reference/cloudcontrol/list-resource-requests.html) |

## Notes

- Source: https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/what-is-cloudcontrolapi.html (Markdown twin https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/what-is-cloudcontrolapi.md; retrieved 2026-12-02; guide Document history latest entry 2025-12-16)
- Source: https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/how-it-works.html (Markdown twin https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/how-it-works.md; retrieved 2026-12-02; guide Document history latest entry 2025-12-16): merged as "How Cloud Control API works" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/getting-started.html (retrieved 2026-12-02): the source page has no code; the `create-resource` command on that page is the first CRUD-L example of the operations this page lists, and this page points to it.
- Omitted: the Topics link list and the "Are you a first-time Cloud Control API user?" section (links to pages in this category).

## Related

- [cloud-control](./README.md)
- [Getting started with Cloud Control API](./getting-started.md)
- [Using Cloud Control API resource types](./resource-types.md)
- [Cloud Control API resource operations](./resource-operations.md)
