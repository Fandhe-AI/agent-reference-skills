---
source: https://docs.aws.amazon.com/lambda/latest/dg/with-kafka-permissions.html
---

# Configuring Lambda execution role permissions

## Signature / Usage

In addition to [accessing your self-managed Kafka cluster](https://docs.aws.amazon.com/lambda/latest/dg/kafka-cluster-auth.html), your Lambda Event Function needs permissions to perform various API actions. You add these permissions to the function's [execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html). If your users need access to any API actions, add the required permissions to the identity policy for the AWS Identity and Access Management (IAM) user or role.

### Required Lambda Event Function permissions

To create and store logs in a log group in Amazon CloudWatch Logs, your Lambda Event Function must have the following permissions in its execution role:
- [logs:CreateLogGroup](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_CreateLogGroup.html)
- [logs:CreateLogStream](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_CreateLogStream.html)
- [logs:PutLogEvents](https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/API_PutLogEvents.html)

### Optional Lambda Event Function permissions

Your Lambda Event Function might also need permissions to:
- Describe your Secrets Manager secret.
- Access your AWS Key Management Service (AWS KMS) customer managed key.
- Access your Amazon VPC.
- Send records of failed invocations to a destination.

#### Secrets Manager and AWS KMS permissions

Depending on the type of access control that you're configuring for your Kafka brokers, your Lambda Event Function might need permission to access your Secrets Manager secret or to decrypt your AWS KMS customer managed key. To access these resources, your function's execution role must have the following permissions:
- [secretsmanager:GetSecretValue](https://docs.aws.amazon.com/secretsmanager/latest/apireference/API_GetSecretValue.html)
- [kms:Decrypt](https://docs.aws.amazon.com/kms/latest/APIReference/API_Decrypt.html)

#### VPC permissions

If only users within a VPC can access your self-managed Apache Kafka cluster, your Lambda Event Function must have permission to access your Amazon VPC resources. These resources include your VPC, subnets, security groups, and network interfaces. To access these resources, your function's execution role must have the following permissions:
- [ec2:CreateNetworkInterface](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateNetworkInterface.html)
- [ec2:DescribeNetworkInterfaces](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeNetworkInterfaces.html)
- [ec2:DescribeVpcs](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeVpcs.html)
- [ec2:DeleteNetworkInterface](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DeleteNetworkInterface.html)
- [ec2:DescribeSubnets](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeSubnets.html)
- [ec2:DescribeSecurityGroups](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeSecurityGroups.html)

### Adding permissions to your execution role

To access other AWS services that your self-managed Apache Kafka cluster uses, Lambda uses the permissions policies that you define in your Lambda Event Function's [execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html).

By default, Lambda is not permitted to perform the required or optional actions for a self-managed Apache Kafka cluster. You must create and define these actions in an identity-based permissions policy attached to your execution role (see [Changing permissions for an IAM role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_update-role-permissions.html)); a trust policy only controls who can assume the role. This example shows how you might create a policy that allows Lambda to access your Amazon VPC resources.

#### JSON

```json
{
        "Version":"2012-10-17",
        "Statement":[
           {
              "Effect":"Allow",
              "Action":[
                 "ec2:CreateNetworkInterface",
                 "ec2:DescribeNetworkInterfaces",
                 "ec2:DescribeVpcs",
                 "ec2:DeleteNetworkInterface",
                 "ec2:DescribeSubnets",
                 "ec2:DescribeSecurityGroups"
              ],
              "Resource":"*"
           }
        ]
     }
```

### Granting users access with an IAM policy

By default, users and roles don't have permission to perform [event source API operations](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html#event-source-mapping-api). To grant access to users in your organization or account, you create or update an identity-based policy. For more information, see [Controlling access to AWS resources using policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_controlling.html) in the *IAM User Guide*.

For troubleshooting authentication and authorization errors, see [Troubleshooting Kafka event source mapping errors](https://docs.aws.amazon.com/lambda/latest/dg/with-kafka-troubleshoot.html).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/with-kafka-permissions.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/with-kafka-permissions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Corrected from the official docs: the execution role's actions are added to an identity-based permissions policy, not an IAM trust policy (a trust policy only controls who can assume the role).
- Omitted: the **Topics** link list (page navigation).
- Intentionally broad: the example policy grants the listed Amazon EC2 actions on all resources (`"Resource":"*"`) as written in the source; review and narrow it for real use.

## Related

- [integrating-other-services](./README.md)
