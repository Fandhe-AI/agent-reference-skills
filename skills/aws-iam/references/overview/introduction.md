---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html
---

# What is IAM?

## Signature / Usage

AWS Identity and Access Management (IAM) is a web service that helps you securely control access to AWS resources. With IAM, you can manage permissions that control which AWS resources users can access. You use IAM to control who is authenticated (signed in) and authorized (has permissions) to use resources. IAM provides the infrastructure necessary to control authentication and authorization for your AWS accounts.

For instructions on setting up your AWS account and creating identities, see [Getting started with IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/getting-started.html).

### Identities

When you create an AWS account, you begin with one sign-in identity called the AWS account *root user* that has complete access to all AWS services and resources. We strongly recommend that you don't use the root user for everyday tasks. For tasks that require root user credentials, see [Tasks that require root user credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#root-user-tasks) in the *IAM User Guide*.

Use IAM to set up other identities in addition to your root user, such as administrators, analysts, and developers, and grant them access to the resources they need to succeed in their tasks.

### Access management

After a user is set up in IAM, they use their sign-in credentials to authenticate with AWS. Authentication is provided by matching the sign-in credentials to a principal (an IAM user, AWS STS federated principal, IAM role, or application) trusted by the AWS account. Next, a request is made to grant the principal access to resources. Access is granted in response to an authorization request if the user has been given permission to the resource. For example, when you first sign in to the console and are on the console Home page, you aren't accessing a specific service. When you select a service, the request for authorization is sent to that service and it looks to see if your identity is on the list of authorized users, what policies are being enforced to control the level of access granted, and any other policies that might be in effect. Authorization requests can be made by principals within your AWS account or from another AWS account that you trust.

Once authorized, the principal can take action or perform operations on resources in your AWS account. For example, the principal could launch a new Amazon Elastic Compute Cloud instance, modify IAM group membership, or delete Amazon Simple Storage Service buckets.

> [!TIP]
> For a 10-minute video introduction to IAM, see [Introduction to AWS Identity and Access Management](https://skillbuilder.aws/learn/M1QWQ1MURQ/introduction-to-aws-identity-and-access-management-iam/W4W2NQF2AR) on the AWS Skill Builder website.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction_access-management.html

```json
{
  "Version":"2012-10-17",
  "Statement": {
    "Effect": "Allow",
    "Action": "dynamodb:*",
    "Resource": "arn:aws:dynamodb:us-east-2:123456789012:table/Books"
  }
}
```

### Service availability

IAM, like many other AWS services, is [eventually consistent](https://wikipedia.org/wiki/Eventual_consistency). IAM achieves high availability by replicating data across multiple servers within Amazon's data centers around the world. If a request to change some data is successful, the change is committed and safely stored. However, the change must be replicated across IAM, which can take some time. Such changes include creating or updating users, groups, roles, or policies. We recommend that you do not include such IAM changes in the critical, high-availability code paths of your application. Instead, make IAM changes in a separate initialization or setup routine that you run less frequently. Also, be sure to verify that the changes have been propagated before production workflows depend on them. For more information, see [Changes that I make are not always immediately visible](https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot.html#troubleshoot_general_eventual-consistency).

### Service cost information

AWS Identity and Access Management (IAM), AWS IAM Identity Center and AWS Security Token Service (AWS STS) are features of your AWS account offered at no additional charge. You are charged only when you access other AWS services using your IAM users or AWS STS temporary security credentials.

IAM Access Analyzer external access analysis is offered at no additional charge. However, you will incur charges for unused access analysis and customer policy checks. For a complete list of charges and prices for IAM Access Analyzer, see [IAM Access Analyzer pricing](https://aws.amazon.com/iam/access-analyzer/pricing).

For information about the pricing of other AWS products, see the [Amazon Web Services pricing page](https://aws.amazon.com/pricing/).

### Integration with other AWS services

IAM is integrated with many AWS services. For a list of AWS services that work with IAM and the IAM features the services support, see [AWS services that work with IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html).

### Getting started with IAM

AWS Identity and Access Management (IAM) helps you securely control access to Amazon Web Services (AWS) and your account resources. IAM can also keep your sign-in credentials private. You don't specifically sign up to use IAM. There is no charge to use IAM.

How you use IAM depends on your job function. See [When do I use IAM?](https://docs.aws.amazon.com/IAM/latest/UserGuide/when-to-use-iam.html) for role-specific guidance.

Use IAM to give identities, such as users and roles, access to resources in your account. For example, you can use IAM with existing users in your corporate directory that you manage external to AWS or you can create users in AWS using AWS IAM Identity Center. Federated identities assume defined IAM roles to access the resources they need. For more information about IAM Identity Center, see [What is IAM Identity Center?](https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html) in the *AWS IAM Identity Center User Guide.*

> [!NOTE]
> IAM is integrated with several AWS products. For a list of services that support IAM, see [AWS services that work with IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html).

To learn about getting started with AWS, creating an administrative user, an AWS Organizations, and using multiple services to solve a problem such as building and launching your first project, see the [Getting Started Resource Center](https://aws.amazon.com/getting-started/).

For hands-on practice with common IAM tasks, see [IAM tutorials](https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorials.html). Tasks include creating roles for cross-account access and using tags for attribute-based access control.

After you set up your account, plan how people and workloads access it. For more information, see [Plan access to your AWS account](https://docs.aws.amazon.com/IAM/latest/UserGuide/gs-identities.html).

Then use [Prepare for least-privilege permissions](https://docs.aws.amazon.com/IAM/latest/UserGuide/getting-started-reduce-permissions.html) to follow the principle of least privilege.

### How IAM works with other AWS services

While IAM is the primary AWS service you will use to manage IAM resources, all other AWS services work with IAM to control access to the resources in your account.

- CloudFormation

  CloudFormation integrates with IAM by allowing you to define and manage IAM resources as part of your CloudFormation templates. You can use CloudFormation to specify the necessary IAM permissions for other AWS resources you provision. CloudFormation also supports the use of IAM roles to manage the credentials required for provisioning and managing your AWS infrastructure, and its drift detection feature helps you maintain the integrity of your IAM configurations.

- AWS CloudShell

  When you access AWS CloudShell, your authentication and authorization are handled through IAM. AWS CloudShell runs within the context of an IAM role assigned to your user or account. When you launch AWS CloudShell, it automatically generates temporary security credentials based on the IAM role assigned to you.

- AWS SDKs

  The AWS SDKs work with IAM by handling the authentication and authorization process, managing AWS credentials, and respecting the permissions and policies defined in IAM to ensure your application can only access the resources it is authorized to use. The SDKs provide mechanisms for obtaining and using temporary security credentials, as well as validating the permissions required for your application's operations.

For a list of AWS services that work with IAM and the IAM features the services support, see [AWS services that work with IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html).

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/getting-started.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/getting-started.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01): merged as "Getting started with IAM" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/iam-cross-service.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/iam-cross-service.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01): merged as "How IAM works with other AWS services" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction_access-management.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the "Access management" section describes granting permissions to principals, and the borrowed policy is the example of such a permission from the page on how permissions and policies provide access management.
- Caution: the borrowed policy allows every DynamoDB action (`dynamodb:*`) on one table; it is an example and must be narrowed to the required actions for real use.
- Source inconsistency: the source says "However, you will incur charges for unused access analysis and customer policy checks."; https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html (retrieved 2026-12-02) states that "IAM Access Analyzer charges for internal access analysis based on the number of resources monitored per internal access analyzer per month."

## Related

- [overview](./README.md)
- [IAM Identities](./id.md)
- [Access management for AWS resources](./access.md)
