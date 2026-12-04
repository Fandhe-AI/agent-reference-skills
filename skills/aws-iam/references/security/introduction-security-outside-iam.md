---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction_security-outside-iam.html
---

# Security features outside IAM

## Signature / Usage

You use IAM to control access to tasks that are performed using the AWS Management Console, the [AWS Command Line Tools](https://aws.amazon.com/tools/#Command_Line_Tools), or service API operations using the [AWS SDKs](https://aws.amazon.com/tools/). Some AWS products have other ways to secure their resources as well. The following list provides some examples, though it is not exhaustive.

**Amazon EC2**  
In Amazon Elastic Compute Cloud you log into an instance with a key pair (for Linux instances) or using a user name and password (for Microsoft Windows instances).  
For more information, see the following documentation:

- [Getting Started with Amazon EC2 Linux Instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/EC2_GetStarted.html) in the *Amazon EC2 User Guide*
- [Getting Started with Amazon EC2 Windows Instances](https://docs.aws.amazon.com/AWSEC2/latest/WindowsGuide/EC2Win_GetStarted.html) in the *Amazon EC2 User Guide*

**Amazon RDS**  
In Amazon Relational Database Service you log into the database engine with a user name and password that are tied to that database.  
For more information, see [Getting Started with Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_GettingStarted.html) in the *Amazon RDS User Guide*.

**Amazon EC2 and Amazon RDS**  
In Amazon EC2 and Amazon RDS you use security groups to control traffic to an instance or database.  
For more information, see the following documentation:

- [Amazon EC2 Security Groups for Linux Instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-network-security.html) in the *Amazon EC2 User Guide*
- [Amazon EC2 Security Groups for Windows Instances](https://docs.aws.amazon.com/AWSEC2/latest/WindowsGuide/using-network-security.html) in the *Amazon EC2 User Guide*
- [Amazon RDS Security Groups](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.RDSSecurityGroups.html) in the *Amazon RDS User Guide*

**WorkSpaces**  
In Amazon WorkSpaces, users sign in to a desktop with a user name and password.  
For more information, see [Getting Started with WorkSpaces](https://docs.aws.amazon.com/workspaces/latest/adminguide/getting_started.html) in the *Amazon WorkSpaces Administration Guide*.

These access control methods are not part of IAM. IAM lets you control how these AWS products are administered—creating or terminating an Amazon EC2 instance, setting up new WorkSpaces desktops, and so on. That is, IAM helps you control the tasks that are performed by making requests to Amazon Web Services, and it helps you control access to the AWS Management Console. However, IAM does not help you manage security for tasks like signing in to an operating system (Amazon EC2), database (Amazon RDS), or desktop (Amazon WorkSpaces).

When you work with a specific AWS product, be sure to read the documentation to learn the security options for all the resources that belong to that product.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2_securitygroups-vpc.html

```json
{
   "Version":"2012-10-17",
   "Statement": [{
      "Effect": "Allow",
      "Action": [
         "ec2:DescribeSecurityGroups",
         "ec2:DescribeSecurityGroupRules",
         "ec2:DescribeTags"
      ],
      "Resource": "*"
    },
    {
      "Effect": "Allow",
      "Action": [
         "ec2:AuthorizeSecurityGroupIngress", 
         "ec2:RevokeSecurityGroupIngress", 
         "ec2:AuthorizeSecurityGroupEgress", 
         "ec2:RevokeSecurityGroupEgress", 
         "ec2:ModifySecurityGroupRules",
         "ec2:UpdateSecurityGroupRuleDescriptionsIngress", 
         "ec2:UpdateSecurityGroupRuleDescriptionsEgress"
      ],
      "Resource": [
         "arn:aws:ec2:{{us-east-1:111122223333}}:security-group/*"
      ],
      "Condition": {
         "StringEquals": {
            "aws:ResourceTag/Department": "Test"
         }
      }
     },     
     {
      "Effect": "Allow",
      "Action": [
         "ec2:ModifySecurityGroupRules"
      ],
      "Resource": [
         "arn:aws:ec2:{{us-east-1:111122223333}}:security-group-rule/*"
      ]
     }
   ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction_security-outside-iam.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction_security-outside-iam.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_ec2_securitygroups-vpc.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page says that Amazon EC2 and Amazon RDS security groups are not part of IAM while IAM controls how they are administered, and the borrowed policy is an IAM identity-based policy that controls managing EC2 security groups.
- Caution: the first statement of the borrowed policy uses `"Resource": "*"`; it is an intentionally broad official example and should be narrowed where the action supports resource-level permissions.

## Related

- [security](./README.md)
- [AWS security credentials](./security-creds.md)
- [Data protection in AWS Identity and Access Management](./data-protection.md)
