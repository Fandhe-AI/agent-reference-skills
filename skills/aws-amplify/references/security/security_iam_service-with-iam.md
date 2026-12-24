---
source: https://docs.aws.amazon.com/amplify/latest/userguide/security_iam_service-with-iam.html
---

# How AWS Amplify works with IAM

## Signature / Usage

Before you use IAM to manage access to AWS Amplify, learn what IAM features are available to use with AWS Amplify.

| IAM feature |  AWS Amplify support | 
| --- | --- | 
| Identity-based policies | Yes | 
| Resource-based policies | No | 
| Policy actions | Yes | 
| Policy resources | Yes | 
| Policy condition keys | Yes | 
| ACLs | No | 
| ABAC (tags in policies) | Partial | 
| Temporary credentials | Yes | 
| Forward access sessions (FAS) | Yes | 
| Service roles | Yes | 
| Service-linked roles | No | 

To get a high-level view of how AWS Amplify and other AWS services work with IAM, see [AWS services that work with IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html) in the *IAM User Guide*.

### AWS Amplify Identity-based policies

 **Supports identity-based policies:** Yes

With IAM identity-based policies, you can specify allowed or denied actions and resources as well as the conditions under which actions are allowed or denied. You can’t specify the principal in an identity-based policy because it applies to the user or role to which it is attached. To learn about all of the elements that you use in a JSON policy, see [IAM JSON policy elements reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements.html) in the *IAM User Guide*.

#### Actions

 **Supports policy actions:** Yes

The `Action` element of an IAM identity-based policy describes the specific action or actions that will be allowed or denied by the policy. Policy actions usually have the same name as the associated AWS API operation. The action is used in a policy to grant permissions to perform the associated operation.

Policy actions in AWS Amplify use the following prefix before the action: `amplifygen3`. Policy statements must include either an `Action` or `NotAction` element. AWS Amplify defines its own set of actions that describe tasks that you can perform with this service.

To specify multiple actions in a single statement, separate them with commas as follows:

```
"Action": [
      "amplifygen3:action1",
      "amplifygen3:action2"
```

To see a list of AWS Amplify actions, see [Actions defined by AWS Amplify](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplifygen3.html#amplifygen3-actions-as-permissions) in the *Service Authorization Reference*.

#### Resources

 **Supports policy resources:** Yes

Administrators can use AWS JSON policies to specify who has access to what. That is, which principal can perform actions on what resources, and under what conditions.

The Resource JSON policy element specifies the object or objects to which the action applies. As a best practice, specify a resource using its Amazon Resource Name (ARN). For actions that don’t support resource-level permissions, use a wildcard (\*) to indicate that the statement applies to all resources.

The `Resource` element specifies the object or objects to which the action applies. Statements must include either a `Resource` or a `NotResource` element. You specify a resource using an ARN or using the wildcard (\*) to indicate that the statement applies to all resources.

```
"Resource" : "*"
```

The Amplify resources have following ARN:

```
arn:${Partition}:amplifygen3:${Region}:${Account}:resource-path-specifier
```

For more information about the format of ARNs, see [Amazon Resource Names (ARNs) and AWS service Namespaces](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html).

For example, to specify the app `my-new-app` in your statement, use the following ARN:

```
"Resource": "arn:aws:amplifygen3:us-east-1:123456789012:app/my-new-app"
```

Some AWS Amplify actions, such as those for creating resources, cannot be performed on a specific resource. In those cases, you must use the wildcard (\*).

```
"Resource": "*"
```

Many Amazon EC2 API actions involve multiple resources. For example, `AttachVolume` attaches an Amazon EBS volume to an instance, so an IAM user must have permissions to use the volume and the instance. To specify multiple resources in a single statement, separate the ARNs with commas.

```
"Resource": [
      "resource1",
      "resource2"
```

To see a list of AWS Amplify resource types and their ARNs, see [Resource types defined by AWS Amplify](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplifygen3.html#amplifygen3-resources-for-iam-policies) in the *Service Authorization Reference*. To learn with which actions you can specify the ARN of each resource, see [Actions defined by AWS Amplify](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplifygen3.html#amplifygen3-actions-as-permissions).

#### Condition keys

 **Supports service-specific policy condition keys:** Yes

Administrators can use AWS JSON policies to specify who has access to what. That is, which principal can perform actions on what resources, and under what conditions.

The Condition element specifies when statements execute based on defined criteria. You can create conditional expressions that use condition operators, such as equals or less than, to match the condition in the policy with values in the request. To see all AWS global condition keys, see AWS global condition context keys in the IAM User Guide.

Amplify defines its own set of condition keys and also supports using some global condition keys. For a list of Amplify condition keys, see [Condition keys for AWS Amplify](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplifygen3.html#amplifygen3-policy-keys) in the *Service Authorization Reference*.

To learn with which actions and resources you can use a condition key, see [Actions defined by AWS Amplify](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplifygen3.html#amplifygen3-actions-as-permissions).

#### Examples

To view examples of AWS Amplify identity-based policies, see [AWS Amplify identity-based policy examples](https://docs.aws.amazon.com/amplify/latest/userguide/security_iam_id-based-policy-examples.html).

### AWS Amplify resource-based policies

 **Supports resource-based policies:** No

Resource-based policies are JSON policy documents that you attach to a resource. Examples of resource-based policies are IAM role trust policies and Amazon S3 bucket policies. In services that support resource-based policies, service administrators can use them to control access to a specific resource. For the resource where the policy is attached, the policy defines what actions a specified principal can perform on that resource and under what conditions. You must specify a principal in a resource-based policy. Principals can include accounts, users, roles, federated users, or AWS services.

### Access control lists (ACLs)

 **Supports ACLs:** No

Access control lists (ACLs) control which principals (account members, users, or roles) have permissions to access a resource. ACLs are similar to resource-based policies, although they do not use the JSON policy document format.

### Attribute-based access control (ABAC) with AWS Amplify

 **Supports ABAC (tags in policies):** Partial

Attribute-based access control (ABAC) is an authorization strategy that defines permissions based on attributes called tags. You can attach tags to IAM entities and AWS resources, then design ABAC policies to allow operations when the principal’s tag matches the tag on the resource.

To control access based on tags, you provide tag information in the [condition element](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition.html) of a policy using the `aws:ResourceTag/key-name`, `aws:RequestTag/key-name`, or `aws:TagKeys` condition keys.

If a service supports all three condition keys for every resource type, then the value is **Yes** for the service. If a service supports all three condition keys for only some resource types, then the value is **Partial**.

### AWS Amplify IAM roles

An [IAM role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html) is an entity within your AWS account that has specific permissions.

#### Using temporary credentials with AWS Amplify

 **Supports temporary credentials:** Yes

You can use temporary credentials to sign in with federation, assume an IAM role, or to assume a cross-account role. You obtain temporary security credentials by calling AWS STS API operations such as [AssumeRole](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html) or [GetFederationToken](https://docs.aws.amazon.com/STS/latest/APIReference/API_GetFederationToken.html).

 AWS Amplify supports using temporary credentials.

#### Forward access sessions for AWS Amplify

 **Supports forward access sessions (FAS):** Yes

When you use an IAM user or role to perform actions in AWS, you are considered a principal. When you use some services, you might perform an action that then initiates another action in a different service. Forward access sessions (FAS) use the permissions of the principal calling an AWS service, combined with the requesting AWS service, to make requests to downstream services. FAS requests are only made when a service receives a request that requires interactions with other AWS services or resources to complete. In this case, you must have permissions to perform both actions.

#### Service roles

 **Supports service roles:** Yes

A service role is an [IAM role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_terms-and-concepts.html#iam-term-service-role) that a service assumes to perform actions on your behalf. An IAM administrator can create, modify, and delete a service role from within IAM. For more information, see [Create a role to delegate permissions to an AWS service](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-service.html) in the *IAM User Guide*.

> [!WARNING]
> Changing the permissions for a service role might break AWS Amplify functionality. Edit service roles only when AWS Amplify provides guidance to do so.

#### Service-linked roles

 **Supports service-linked roles:** No

A service-linked role is a type of service role that is linked to an AWS service. The service can assume the role to perform an action on your behalf. Service-linked roles appear in your AWS account and are owned by the service. An IAM administrator can view, but not edit, the permissions for service-linked roles.

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/security_iam_service-with-iam.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/security_iam_service-with-iam.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Omitted: the **Topics** link list of the source page.
- Mechanical change: heading levels are shifted under the template sections; callouts are written as GitHub alerts; the bare `Warning` / `Note` title line of a callout is replaced by the alert type; the `{{key-name}}` placeholders that the twin writes are written as `key-name`, without the space after them; links are written as absolute URLs of the official pages; the wording is unchanged.

## Related

- [README](./README.md)
- [Identity and access management for AWS Amplify](./security-iam.md)
- [AWS Amplify identity-based policy examples](./security_iam_id-based-policy-examples.md)
