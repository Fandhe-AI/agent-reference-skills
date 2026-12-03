---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/resources.html
---

# Resources to learn more about IAM

## Signature / Usage

IAM is a rich product, and you'll find many resources to help you learn more about how IAM can help you secure your AWS account and resources.

### Identities

Consult these resources for creating, managing, and using identities.

- [Manage identities in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-sso.html) – Procedural information about creating users and group in IAM Identity Center.
- **[IAM Identities](https://docs.aws.amazon.com/IAM/latest/UserGuide/id.html)** – An in-depth discussion of users, groups, and roles.

### Credentials (passwords, access keys, and MFA devices)

Review the following guides to manage passwords, access keys, and MFA devices for your AWS account and for IAM users.

- **[User passwords in AWS](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords.html)** – Describes options for managing passwords for IAM users in your account.
- **[Manage access keys for IAM users](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html)** –  Describes how *access keys* work and how you can use them to make programmatic calls to AWS. There are other more secure alternatives to access keys that we recommend you consider first. For more information, see [Considerations and alternatives for long-term access keys](https://docs.aws.amazon.com/general/latest/gr/aws-sec-cred-types.html#alternatives-to-long-term-access-keys) in the *AWS General Reference guide*.
- **[AWS Multi-factor authentication in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html)** – Describes how to configure your account and IAM users to require both a password and a one-time use code that is generated on a device before sign-in is allowed. (This is sometimes called two-factor authentication.)

For general information about the types of credentials you use to access Amazon Web Services, see **[AWS Security Credentials](https://docs.aws.amazon.com/general/latest/gr/aws-security-credentials.html)** in the *AWS General Reference guide*..

### Permissions and policies

Learn the inner workings of IAM policies and find tips on the best ways to confer permissions:

- **[Policies and permissions in AWS Identity and Access Management](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html)** – Introduces the policy language that is used to define permissions. Describes how permissions can be attached to users or groups or, for some AWS products, to resources themselves.
- **[IAM JSON policy element reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements.html)** – Provides descriptions and examples of each policy language element.
- **[IAM policy validation](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_policy-validator.html)** – Find resources for JSON policy validation.
- **[Example IAM identity-based policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_examples.html)** – Shows examples of policies for common tasks in various AWS products.
- **[AWS Policy Generator](https://aws.amazon.com/blogs/aws/aws-policy-generator/)** – Create custom policies by choosing products and actions from a list.
- **[IAM Policy Simulator](https://policysim.aws.amazon.com/)** – Test whether a policy would allow or deny a specific request to AWS.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html

```json
{
  "Version":"2012-10-17",
  "Statement": {
    "Effect": "Allow",
    "Action": "s3:ListBucket",
    "Resource": "arn:aws:s3:::amzn-s3-demo-bucket"
  }
}
```

### Federation and delegation

You can grant access to resources in your AWS account for users who are authenticated (signed in) elsewhere. These can be IAM users in another AWS account (known as *delegation*), users who are authenticated with your organization's sign-in process, or users from an Internet identity provider like Login with Amazon, Facebook, Google, or any other OpenID Connect (OIDC) compatible identity provider. In these cases, the users get temporary security credentials to access AWS resources.

- **[IAM tutorial: Delegate access across AWS accounts using IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_cross-account-with-roles.html)** – Guides you through granting cross-account access to an IAM user in another AWS account.
- **[Common scenarios for temporary credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp.html#sts-introduction)** – Describes ways in which users can be federated into AWS after being authenticated outside of AWS.

### IAM and other AWS products

Most AWS products are integrated with IAM so that you can use IAM features to help protect access to the resources in those products. The following resources discuss IAM and security for some of the most popular AWS products. For a complete list of products that work with IAM, including links to more information on each, see [AWS services that work with IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html).

#### Using IAM with Amazon EC2

- [Controlling Access to Amazon EC2 Resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/UsingIAM.html) – Describes how to use IAM features to permit users to administer Amazon EC2 instances, volumes, and more.
- [Use instance profiles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2_instance-profiles.html) – Describes how to use IAM roles to securely provide credentials for applications that run on Amazon EC2 instances and that need access to other AWS products.

#### Using IAM with Amazon S3

- [Managing Access Permissions to Your Amazon S3 Resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-access-control.html) – Discusses the Amazon S3 security model for buckets and objects, which includes IAM policies.
- [Writing IAM Policies: Grant Access to User-Specific Folders in an Amazon S3 Bucket](https://aws.amazon.com/blogs/security/writing-iam-policies-grant-access-to-user-specific-folders-in-an-amazon-s3-bucket) – Discusses how to let users protect their own folders in Amazon S3. (For more posts about Amazon S3 and IAM, choose the **S3** tag below the title of the blog post.)

#### Using IAM with Amazon RDS

- [Using AWS Identity and Access Management (IAM) to Manage Access to Amazon RDS Resources](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAM.html) – Describes how to use IAM to control access to database instances, database snapshots, and more.
- [A Primer on RDS Resource-Level Permissions](https://aws.amazon.com/blogs/security/a-primer-on-rds-resource-level-permissions) – Describes how to use IAM to control access to specific Amazon RDS instances.

#### Using IAM with Amazon DynamoDB

- [Using IAM to Control Access to DynamoDB Resources](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/UsingIAMWithDDB.html) – Describes how to use IAM to permit users to administer DynamoDB tables and indexes.
- The following video (8:55) explains how to provide access control for individual DynamoDB database items or attributes (or both).

### General security practices

Find expert tips and guidance on the best ways to secure your AWS account and resources:

- **[Best Practices for Security, Identity, &, Compliance](https://aws.amazon.com/architecture/security-identity-compliance)** – Find resources for how to manage security across AWS accounts and products, including suggestions for security architecture, use of IAM, encryption and data security, and more.
- **[Identity and Access Management](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/identity-and-access-management.html)** – The AWS Well-Architected Framework helps you understand key concepts, design principles, and architectural best practices for designing and running workloads in the cloud.
- **[Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html)** – Offers recommendations for ways to use IAM to help secure your AWS account and resources.
- **[AWS CloudTrail User Guide](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/)** – Use AWS CloudTrail to track a history of API calls made to AWS and store that information in log files. This helps you determine which users and accounts accessed resources in your account, when the calls were made, what actions were requested, and more.

### General resources

Explore the following resources to learn more about IAM and AWS.

- **[Product Information for IAM](https://aws.amazon.com/iam/)** – General information about the AWS Identity and Access Management product.
- **[AWS re:Post for AWS Identity and Access Management](https://forums.aws.amazon.com/forum.jspa?forumID=76)** – Visit AWS re:Post to discuss technical questions related to IAM with the AWS community.
- [Classes & Workshops](https://aws.amazon.com/training/course-descriptions/) – Links to role-based and specialty courses, in addition to self-paced labs to help sharpen your AWS skills and gain practical experience.
- [AWS Developer Center](https://aws.amazon.com/developer/?ref=docs_id=res1) – Explore tutorials, download tools, and learn about AWS developer events.
- [AWS Developer Tools](https://aws.amazon.com/developer/tools/?ref=docs_id=res1) – Links to developer tools, SDKs, IDE toolkits, and command line tools for developing and managing AWS applications.
- [Getting Started Resource Center](https://aws.amazon.com/getting-started/?ref=docs_id=res1) – Learn how to set up your AWS account, join the AWS community, and launch your first application.
- [Hands-On Tutorials](https://aws.amazon.com/getting-started/hands-on/?ref=docs_id=res1) – Follow step-by-step tutorials to launch your first application on AWS.
- [AWS Whitepapers](https://aws.amazon.com/whitepapers/) – Links to a comprehensive list of technical AWS whitepapers, covering topics such as architecture, security, and economics and authored by AWS Solutions Architects or other technical experts.
- [AWS Support Center](https://console.aws.amazon.com/support/home#/) – The hub for creating and managing your AWS Support cases. Also includes links to other helpful resources, such as forums, technical FAQs, service health status, and AWS Trusted Advisor.
- [Support](https://aws.amazon.com/premiumsupport/) – The primary webpage for information about Support, a one-on-one, fast-response support channel to help you build and run applications in the cloud.
- [Contact Us](https://aws.amazon.com/contact-us/) – A central contact point for inquiries concerning AWS billing, account, events, abuse, and other issues.
- [AWS Site Terms](https://aws.amazon.com/terms/) – Detailed information about our copyright and trademark; your account, license, and site access; and other topics.

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/resources.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/resources.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the "Permissions and policies" section points to the policy language and examples, and the borrowed policy is a minimal identity-based policy example from the policies and permissions page.
- Omitted: the Topics link list (page navigation).
- Omitted: 1 image(s) (a video thumbnail); the sentence that refers to the video is kept, and the figures are not reproduced.

## Related

- [overview](./README.md)
- [What is IAM?](./introduction.md)
- [Access management for AWS resources](./access.md)
