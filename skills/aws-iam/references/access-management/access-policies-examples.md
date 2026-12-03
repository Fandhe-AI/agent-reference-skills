---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_examples.html
---

# Example IAM identity-based policies

## Signature / Usage

A [policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) is an object in AWS that, when associated with an identity or resource, defines their permissions. AWS evaluates these policies when an IAM principal (user or role) makes a request. Permissions in the policies determine whether the request is allowed or denied. Most policies are stored in AWS as JSON documents that are attached to an IAM identity (user, group of users, or role). Identity-based policies include AWS managed policies, customer managed policies, and inline policies. To learn how to create an IAM policy using these example JSON policy documents, see [Creating policies using the JSON editor](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_create-console.html#access_policies_create-json-editor).

By default all requests are denied, so you must provide access to the services, actions, and resources that you intend for the identity to access. If you also want to allow access to complete the specified actions in the IAM console, you need to provide additional permissions.

The following library of policies can help you define permissions for your IAM identities. After you find the policy that you need, choose **view this policy** to view the JSON for the policy. You can use the JSON policy document as a template for your own policies.

> [!NOTE]
> If you would like to submit a policy to be included in this reference guide, use the **Feedback** button at the bottom of this page.

### Example policies: AWS
- Allows access during a specific range of dates. ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws-dates.html).)
- Allows enabling and disabling AWS Regions. ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws-enable-disable-regions.html).)
- Allows MFA-authenticated users to manage their own credentials on the **Security credentials** page. ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_my-sec-creds-self-manage.html).)
- Allows specific access when using MFA during a specific range of dates. ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_mfa-dates.html).)
- Allows users to manage their own credentials on the **Security credentials** page. ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_my-sec-creds-self-manage-no-mfa.html).)
- Allows users to manage their own MFA device on the **Security credentials** page. ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_my-sec-creds-self-manage-mfa-only.html).)
- Allows users to manage their own password on the **Security credentials** page. ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_my-sec-creds-self-manage-password-only.html).)
- Allows users to manage their own password, access keys, and SSH public keys on the **Security credentials** page. ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_my-sec-creds-self-manage-pass-accesskeys-ssh.html).)
- Denies access to AWS based on the requested Region. ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_deny-requested-region.html).)
- Denies access to AWS based on the source IP address. ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_deny-ip.html).)

### Example policy: AWS Data Exchange
- Deny access to Amazon S3 resources outside of your account except AWS Data Exchange. ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_resource_account_data_exch.html).)

### Example policies: AWS Data Pipeline
- Denies access to pipelines that a user did not create ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_datapipeline_not-owned.html).)

### Example policies: Amazon DynamoDB
- Allows access to a specific Amazon DynamoDB table ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_dynamodb_specific-table.html).)
- Allows access to specific Amazon DynamoDB attributes ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_dynamodb_attributes.html).)
- Allows item-level access to Amazon DynamoDB based on an Amazon Cognito ID ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_dynamodb_items.html).)

### Example policies: Amazon EC2
- Allows attaching or detaching Amazon EBS volumes to Amazon EC2 instances based on tags ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2_ebs-owner.html).)
- Allows launching Amazon EC2 instances in a specific subnet, programmatically and in the console ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2_instances-subnet.html).)
- Allows managing Amazon EC2 security groups associated with a specific VPC, programmatically and in the console ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2_securitygroups-vpc.html).)
- Allows starting or stopping Amazon EC2 instances a user has tagged, programmatically and in the console ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2_tag-owner.html).)
- Allows starting or stopping Amazon EC2 instances based on resource and principal tags, programmatically and in the console ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2-start-stop-tags.html).)
- Allows starting or stopping Amazon EC2 instances when the resource and principal tags match ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2-start-stop-match-tags.html).)
- Allows full Amazon EC2 access within a specific Region, programmatically and in the console. ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2_region.html).)
- Allows starting or stopping a specific Amazon EC2 instance and modifying a specific security group, programmatically and in the console ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2_instance-securitygroup.html).)
- Denies access to specific Amazon EC2 operations without MFA ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2_require-mfa.html).)
- Limits terminating Amazon EC2 instances to a specific IP address range ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2_terminate-ip.html).)

### Example policies: AWS Identity and Access Management (IAM)
- Allows access to the policy simulator API ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_policy-sim.html).)
- Allows access to the policy simulator console ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_policy-sim-console.html).)
- Allows assuming any roles that have a specific tag, programmatically and in the console ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam-assume-tagged-role.html).)
- Allows and denies access to multiple services, programmatically and in the console ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_multiple-services-console.html).)
- Allows adding a specific tag to an IAM user with a different specific tag, programmatically and in the console ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam-add-tag.html).)
- Allows adding a specific tag to any IAM user or role, programmatically and in the console ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam-add-tag-user-role.html).)
- Allows creating a new user only with specific tags ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam-new-user-tag.html).)
- Allows generating and retrieving IAM credential reports ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam-credential-report.html).)
- Allows managing a group's membership, programmatically and in the console ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_manage-group-membership.html).)
- Allows managing a specific tag ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam-manage-tags.html).)
- Allows passing an IAM role to a specific service ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam-passrole-service.html).)
- Allows read-only access to the IAM console without reporting ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_read-only-console-no-reporting.html).)
- Allows read-only access to the IAM console ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_read-only-console.html).)
- Allows specific users to manage a group, programmatically and in the console ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_users-manage-group.html).)
- Allows setting the account password requirements, programmatically and in the console ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_set-account-pass-policy.html).)
- Allows using the policy simulator API for users with a specific path ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_policy-sim-path.html).)
- Allows using the policy simulator console for users with a specific path ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_policy-sim-path-console.html).)
- Allows IAM users to self-manage an MFA device. ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_mfa-selfmanage.html).)
- Allows IAM users to set their own credentials, programmatically and in the console. ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_credentials_console.html).)
- Allows viewing service last accessed information for an AWS Organizations policy in the IAM console. ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_service-accessed-data-orgs.html).)
- Limits managed policies that can be applied to an IAM user, group, or role ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_iam_limit-managed.html).)
- Allows access to IAM policies only in your account ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/resource_examples_iam_policies_resource_account.html).)

### Example policies: agent and workload identity

**Preview release**  
Agent and workload identity is in preview release for AWS Identity and Access Management (IAM) and is subject to change.
- Allows an identity administrator to create and manage workload identity providers and templates. ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_agent-workload-manage.html).)
- Allows turning on agent and workload identity from the Amazon EKS and AgentCore consoles. ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_agent-workload-enable-console.html).)
- Allows creating templates in a member account under an organization-level provider. ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_agent-workload-member-templates.html).)
- Allows an agent or workload to get a JWT-SVID or X.509 certificate. ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_agent-workload-credentials.html).)

### Example policies: AWS Lambda
- Allows an AWS Lambda function to access an Amazon DynamoDB table ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_lambda-access-dynamodb.html).)

### Example policies: Amazon RDS
- Allows full Amazon RDS database access within a specific Region. ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_rds_region.html).)
- Allows restoring Amazon RDS databases, programmatically and in the console ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_rds_db-console.html).)
- Allows tag owners full access to Amazon RDS resources that they have tagged ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_rds_tag-owner.html).)

### Example policies: Amazon S3
- Allows an Amazon Cognito user to access objects in their own Amazon S3 bucket ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_cognito-bucket.html).)
- Allows a user with temporary credentials to access their own home directory in Amazon S3, programmatically and in the console ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_federated-home-directory-console.html).)
- Allows full S3 access, but explicitly denies access to the Production bucket if the administrator has not signed in using MFA within the last thirty minutes ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_full-access-except-production.html).)
- Allows IAM users to access their own home directory in Amazon S3, programmatically and in the console ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_home-directory-console.html).)
- Allows a user to manage a single Amazon S3 bucket and denies every other AWS action and resource ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_deny-except-bucket.html).)
- Allows `Read` and `Write` access to a specific Amazon S3 bucket ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_rw-bucket.html).)
- Allows `Read` and `Write` access to a specific Amazon S3 bucket, programmatically and in the console ([View this policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_rw-bucket-console.html).)

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2_ebs-owner.html

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "ec2:AttachVolume",
                "ec2:DetachVolume"
            ],
            "Resource": "arn:aws:ec2:*:*:instance/*",
            "Condition": {
                "StringEquals": {"aws:ResourceTag/{{Department}}": "{{Development}}"}
            }
        },
        {
            "Effect": "Allow",
            "Action": [
                "ec2:AttachVolume",
                "ec2:DetachVolume"
            ],
            "Resource": "arn:aws:ec2:*:*:volume/*",
            "Condition": {
                "StringEquals": {"aws:ResourceTag/{{VolumeUser}}": "${aws:username}"}
            }
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_examples.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_examples.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2_ebs-owner.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; one of the example policies this page lists, scoped by resource tags.

## Related

- [access-management](./README.md)
- [AWS: Allows access based on date and time](./reference-policies-examples-aws-dates.md)
- [AWS: Allows enabling and disabling AWS Regions](./reference-policies-examples-aws-enable-disable-regions.md)
- [AWS: Allows MFA-authenticated IAM users to manage their own credentials on the Security credentials page](./reference-policies-examples-aws-my-sec-creds-self-manage.md)
- [AWS: Allows specific access using MFA within specific dates](./reference-policies-examples-aws-mfa-dates.md)
- [AWS: Allows IAM users to manage their own credentials on the Security credentials page](./reference-policies-examples-aws-my-sec-creds-self-manage-no-mfa.md)
- [AWS: Allows MFA-authenticated IAM users to manage their own MFA device on the Security credentials page](./reference-policies-examples-aws-my-sec-creds-self-manage-mfa-only.md)
- [AWS: Allows IAM users to change their own console password on the Security credentials page](./reference-policies-examples-aws-my-sec-creds-self-manage-password-only.md)
- [AWS: Allows IAM users to manage their own password, access keys, and SSH public keys on the Security credentials page](./reference-policies-examples-aws-my-sec-creds-self-manage-pass-accesskeys-ssh.md)
- [AWS: Denies access to AWS based on the requested Region](./reference-policies-examples-aws-deny-requested-region.md)
- [AWS: Denies access to AWS based on the source IP](./reference-policies-examples-aws-deny-ip.md)
- [AWS: Deny access to Amazon S3 resources outside your account except AWS Data Exchange](./reference-policies-examples-resource-account-data-exch.md)
- [AWS Data Pipeline: Denies access to DataPipeline pipelines that a user did not create](./reference-policies-examples-datapipeline-not-owned.md)
- [Amazon DynamoDB: Allows access to a specific table](./reference-policies-examples-dynamodb-specific-table.md)
- [Amazon DynamoDB: Allows access to specific attributes](./reference-policies-examples-dynamodb-attributes.md)
- [Amazon DynamoDB: Allows item-level access to DynamoDB based on an Amazon Cognito ID](./reference-policies-examples-dynamodb-items.md)
- [Amazon EC2: Attach or detach Amazon EBS volumes to EC2 instances based on tags](./reference-policies-examples-ec2-ebs-owner.md)
