---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/business-use-cases.html
---

# Business use cases for IAM

## Signature / Usage

A simple business use case for IAM can help you understand basic ways you might implement the service to control the AWS access that your users have. The use case is described in general terms, without the mechanics of how you'd use the IAM API to achieve the results you want. 

This use case looks at two typical ways a fictional company called Example Corp might use IAM. The first scenario considers Amazon Elastic Compute Cloud (Amazon EC2). The second considers Amazon Simple Storage Service (Amazon S3). 

For more information about using IAM with other services from AWS, see [AWS services that work with IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html).

**Topics**
- [Initial setup of example corp](https://docs.aws.amazon.com/IAM/latest/UserGuide/business-use-cases.html#InitSetupExampleCorp_IAM)
- [Use case for IAM with Amazon EC2](https://docs.aws.amazon.com/IAM/latest/UserGuide/business-use-cases.html#UseCase_EC2)
- [Use case for IAM with Amazon S3](https://docs.aws.amazon.com/IAM/latest/UserGuide/business-use-cases.html#UseCase_S3)

### Initial setup of example corp

Nikki Wolf and Mateo Jackson are the founders of Example Corp. Upon starting the company, they create an AWS account and set up AWS IAM Identity Center (IAM Identity Center) to create administrative accounts to use with their AWS resources. When you set up account access for the administrative user, IAM Identity Center creates a corresponding IAM role. This role, which is controlled by IAM Identity Center, is created in the relevant AWS account, and the policies specified in the **AdministratorAccess** permission set are attached to the role.

Since they now have administrator accounts, Nikki and Mateo no longer need to use their root user to access their AWS account. They plan to only use the root user to complete the tasks that only the root user can perform. After reviewing the security best practices they configure multi-factor authentication (MFA) for their root user credentials and decide how to safeguard their root user credentials.

As their company grows, they hire employees to work as developers, admins, testers, managers, and system administrators. Nikki is in charge of operations, while Mateo manages the engineering teams. They set up an Active Directory Domain Server to manage the employees accounts and manage access to internal company resources.

To give their employees access to AWS resources, they use IAM Identity Center to connect their company's Active Directory to their AWS account. 

Because they connected Active Directory to IAM Identity Center, the users, group, and group membership are synchronized and defined. They must assign permission sets and roles to the different groups to give the users the correct level of access to AWS resources. They use [AWS managed policies for job functions](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_job-functions.html) in the AWS Management Console to create these permissions sets:
- *Administrator*
- *Billing*
- *Developers*
- *Network administrators*
- *Database administrators*
- *System administrators*
- *Support users*

Then they assign these permissions sets to the roles assigned to their Active Directory groups.

For a step-by-step guide describing the initial configuration of IAM Identity Center, see [Getting started](https://docs.aws.amazon.com/singlesignon/latest/userguide/get-started-assign-account-access-admin-user.html) in the *AWS IAM Identity Center User Guide*. For more information about provisioning IAM Identity Center user access, see [Single sign-on access to AWS accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/useracces.html) in the *AWS IAM Identity Center User Guide*.

### Use case for IAM with Amazon EC2

A company like Example Corp typically uses IAM to interact with services like Amazon EC2. To understand this part of the use case, you need a basic understanding of Amazon EC2. For more information about Amazon EC2, see the [Amazon EC2 User Guide](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/).

#### Amazon EC2 permissions for the user groups

To provide "perimeter" control, Nikki adds a statement to the permission sets (and therefore to the roles that IAM Identity Center creates from them) that Example Corp assigns to its Active Directory groups. The statement denies any AWS request if the originating IP address is outside Example Corp's corporate network.

At Example Corp, different Active Directory groups, through their permission sets, require different permissions:
- **System administrators** – Need permission to create and manage AMIs, instances, snapshots, volumes, security groups, and so on. Nikki attaches the `AmazonEC2FullAccess` AWS managed policy to the permission set assigned to the SysAdmins group, which gives members of the group permission to use all the Amazon EC2 actions.
- **Developers** – Need the ability to work with instances only. Mateo therefore adds a policy to the Developers permission set that allows developers to call `DescribeInstances`, `RunInstances`, `StopInstances`, `StartInstances`, and `TerminateInstances`. 

> [!NOTE]
> Amazon EC2 uses SSH keys, Windows passwords, and security groups to control who has access to the operating system of specific Amazon EC2 instances. There's no method in the IAM system to allow or deny access to the operating system of a specific instance.

- **Support users** – Should not be able to perform any Amazon EC2 actions except listing the Amazon EC2 resources currently available. Therefore, Nikki adds a policy to the Support users permission set that only lets them call Amazon EC2 "Describe" API operations.

For examples of what these policies might look like, see [Example IAM identity-based policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_examples.html) and [Using AWS Identity and Access Management](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/index.html?UsingIAM.html) in the *Amazon EC2 User Guide*.

#### User's job function change

At some point, one of the developers, Paulo Santos, changes job functions and becomes a manager. As a manager, Paulo becomes part of the Support users group so that he can open support cases for his developers. Mateo moves Paulo from the Developers Active Directory group to the Support users group, so that IAM Identity Center assigns him the Support users permission set instead. As a result of this move, his ability to interact with Amazon EC2 instances is limited. He can't launch or start instances. He also can't stop or terminate existing instances, even if he was the user who launched or started the instance. He can list only the instances that Example Corp users have launched.

### Use case for IAM with Amazon S3

Companies like Example Corp would also typically use IAM with Amazon S3. John has created an Amazon S3 bucket for the company called *amzn-s3-demo-bucket*.

This section uses a separate configuration of IAM users and IAM user groups, as in the source. The policies below apply to those IAM users and groups, not to the IAM Identity Center role sessions described in the initial setup. For employees who sign in through IAM Identity Center, attach equivalent policies to permission sets instead.

#### Creation of other users and user groups

As employees, Zhang Wei and Mary Major each need to be able to create their own data in the company's bucket. They also need to read and write shared data that all developers work on. To enable this, Mateo logically arranges the data in amzn-s3-demo-bucket using an Amazon S3 key prefix scheme as shown in the following figure.

```
/amzn-s3-demo-bucket
    /home
        /zhang
        /major
    /share
        /developers
        /managers
```

Mateo divides the `/amzn-s3-demo-bucket` into a set of home directories for each employee, and a shared area for groups of developers and managers.

Now Mateo creates a set of policies to assign permissions to the users and user groups:
- **Home directory access for Zhang** – Mateo attaches a policy to Wei that lets him read, write, and list any objects with the Amazon S3 key prefix `/amzn-s3-demo-bucket/home/zhang/` 
- **Home directory access for Major** – Mateo attaches a policy to Mary that lets her read, write, and list any objects with the Amazon S3 key prefix `/amzn-s3-demo-bucket/home/major/`
- **Shared directory access for the developers user group** – Mateo attaches a policy to the user group that lets developers read, write, and list any objects in `/amzn-s3-demo-bucket/share/developers/`
- **Shared directory access for the managers user group** – Mateo attaches a policy to the user group that lets managers read, write, and list objects in `/amzn-s3-demo-bucket/share/managers/`

> [!NOTE]
> Amazon S3 doesn't automatically give a user who creates a bucket or object permission to perform other actions on that bucket or object. Therefore, in your IAM policies, you must explicitly give users permission to use the Amazon S3 resources they create.

For examples of what these policies might look like, see [Access Control](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingAuthAccess.html) in the *Amazon Simple Storage Service User Guide*. For information on how policies are evaluated at runtime, see [Policy evaluation logic](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html). 

#### User's job function change

At some point, one of the developers, Zhang Wei, changes job functions and becomes a manager. We assume that he no longer needs access to the documents in the `share/developers` directory. Mateo, as an admin, moves Wei to the `Managers` user group and out of the `Developers` user group. With just that simple reassignment, Wei automatically gets all permissions granted to the `Managers` user group, but can no longer access data in the `share/developers` directory.

#### Integration with a third-party business

Organizations often work with partner companies, consultants, and contractors. Example Corp has a partner called the Widget Company, and a Widget Company employee named Shirley Rodriguez needs to put data into a bucket for Example Corp's use. Nikki creates a user group called *WidgetCo* and a user named `Shirley` and adds Shirley to the WidgetCo user group. Nikki also creates a special bucket called *amzn-s3-demo-bucket1* for Shirley to use.

Nikki updates existing policies or adds new ones to accommodate the partner Widget Company. For example, Nikki can create a new policy that denies members of the WidgetCo user group the ability to use any actions other than write. This policy would be necessary only if there's a broad policy that gives all users access to a wide set of Amazon S3 actions.

## Notes

- Corrected from the official docs: the source describes the perimeter Deny and the EC2 permissions as policies attached to IAM user groups (AllUsers, SysAdmins, Developers, Support users). Employees in this scenario sign in through Active Directory and IAM Identity Center, and IAM group policies do not apply to those role sessions, so the text above attaches them to the permission sets (and the roles created from them). In an IAM-user setup, the same policies would instead be attached to IAM user groups.
- Clarified: the Amazon S3 use case (home directories, shared directories, job function change, WidgetCo) is an independent setup that uses IAM users and IAM user groups. Policies attached to IAM users and groups do not apply to IAM Identity Center role sessions.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/business-use-cases.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/business-use-cases.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)

## Related

- [getting-started](./README.md)
- [Root user best practices for your AWS account](./root-user-best-practices.md)
- [IAM tutorial: Delegate access across AWS accounts using IAM roles](./tutorial-cross-account-with-roles.md)
