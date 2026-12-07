---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.create-cluster.html
---

# Creating a DAX cluster

## Signature / Usage

This section walks you through the first-time setup and usage of Amazon DynamoDB Accelerator (DAX) in your default Amazon Virtual Private Cloud (Amazon VPC) environment. You can create your first DAX cluster using either the AWS Command Line Interface (AWS CLI) or the AWS Management Console.

After you create your DAX cluster, you can access it from an Amazon EC2 instance running in the same VPC. You can then use your DAX cluster with an application program. For more information, see [Developing with the DynamoDB Accelerator (DAX) client](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.html).

### Creating an IAM service role for DAX to access DynamoDB

For your DAX cluster to access DynamoDB tables on your behalf, you must create a *service role*. A service role is an AWS Identity and Access Management (IAM) role that authorizes an AWS service to act on your behalf. The service role allows DAX to access your DynamoDB tables, as if you were accessing those tables yourself. You must create the service role before you can create the DAX cluster.

If you are using the console, the workflow for creating a cluster checks for the presence of a pre-existing DAX service role. If none is found, the console creates a new service role for you. For more information, see [Step 2: Create a DAX cluster using the AWS Management Console](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.create-cluster.console.html#DAX.create-cluster.console.create-cluster).

If you are using the AWS CLI, you must specify a DAX service role that you have created previously. Otherwise, you need to create a new service role beforehand. For more information, see [Step 1: Create an IAM service role for DAX to access DynamoDB using the AWS CLI](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.create-cluster.cli.html#DAX.create-cluster.cli.create-service-role).

#### Permissions required to create a service role

The AWS managed `AdministratorAccess` policy provides all the permissions needed for creating a DAX cluster and a service role. If your user has `AdministratorAccess` attached, no further action is needed.

Otherwise, you must add the following permissions to your IAM policy so that your user can create the service role:
- `iam:CreateRole`
- `iam:CreatePolicy`
- `iam:AttachRolePolicy`
- `iam:PassRole`

Attach these permissions to the user who is trying to perform the action.

> [!NOTE]
> The `iam:CreateRole`, `iam:CreatePolicy`, `iam:AttachRolePolicy`, and `iam:PassRole` permissions are not included in the AWS managed policies for DynamoDB. This is by design because these permissions provide the possibility of privilege escalation: That is, a user could use these permissions to create a new administrator policy and then attach that policy to an existing role. For this reason, you (the administrator of your DAX cluster) must explicitly add these permissions to your policy.

#### Troubleshooting

If your user policy is missing the `iam:CreateRole`, `iam:CreatePolicy`, and `iam:AttachRolePolicy` permissions, you will get error messages. The following table lists these messages and describes how to correct the problems.

For more information about the IAM policies required for DAX cluster administration, see [DAX access control](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.access-control.html).

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.create-cluster.cli.html

```
aws dax create-cluster \
    --cluster-name mydaxcluster \
    --node-type dax.r4.large \
    --replication-factor 3 \
    --iam-role-arn {{roleARN}} \
    --subnet-group my-subnet-group \
    --sse-specification Enabled=true \
    --region us-west-2
```

## Options / Props

### Troubleshooting

| If you see this error message... | Do the following: |
| --- | --- |
| User: arn:aws:iam::{{accountID}}:user/{{userName}} is not authorized to perform: iam:CreateRole on resource: arn:aws:iam::{{accountID}}:role/service-role/{{roleName}}  | Add iam:CreateRole to your user policy. |
| User: arn:aws:iam::{{accountID}}:user/{{userName}} is not authorized to perform: iam:CreatePolicy on resource: policy {{policyName}} |  Add iam:CreatePolicy to your user policy. |
| User: arn:aws:iam::{{accountID}}:user/{{userName}} is not authorized to perform: iam:AttachRolePolicy on resource: role {{daxServiceRole}} | Add iam:AttachRolePolicy to your user policy. |

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.create-cluster.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.create-cluster.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: the "Topics" link list (the category README lists the pages) of the source page.
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.create-cluster.cli.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; relevant because the borrowed `aws dax create-cluster` command is how the cluster described on this page is created from the AWS CLI.
- Corrected from the official docs: the source says "`iam:AttachPolicy`"; the same page (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.create-cluster.html, retrieved 2026-12-02) lists `iam:AttachRolePolicy` in "Permissions required to create a service role" and in the Troubleshooting table, so the Troubleshooting paragraph uses `iam:AttachRolePolicy`.
- Caution: the source says that the AWS managed `AdministratorAccess` policy provides all the permissions needed. That policy is far broader than creating a DAX cluster and a service role; in production, grant only the `iam:CreateRole`, `iam:CreatePolicy`, `iam:AttachRolePolicy` and `iam:PassRole` permissions that the page lists, because those permissions can allow privilege escalation.

## Related

- [in-memory-acceleration-with-dax](./README.md)
- [dax-concepts-cluster](./dax-concepts-cluster.md)
- [dax-create-cluster-dax-and-ipv6](./dax-create-cluster-dax-and-ipv6.md)
