---
source: https://docs.aws.amazon.com/amplify/latest/userguide/security-iam-awsmanpol.html
---

# AWS managed policies for AWS Amplify

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

An AWS managed policy is a standalone policy that is created and administered by AWS. AWS managed policies are designed to provide permissions for many common use cases so that you can start assigning permissions to users, groups, and roles.

Keep in mind that AWS managed policies might not grant least-privilege permissions for your specific use cases because they’re available for all AWS customers to use. We recommend that you reduce permissions further by defining [customer managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html#choosing-managed-or-inline) that are specific to your use cases.

You cannot change the permissions defined in AWS managed policies. If AWS updates the permissions defined in an AWS managed policy, the update affects all principal identities (users, groups, and roles) that the policy is attached to. AWS is most likely to update an AWS managed policy when a new AWS service is launched or new API operations become available for existing services.

For more information, see [AWS managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html#aws-managed-policies) in the *IAM User Guide*.

### AWS managed policy: AmplifyGen3ServiceRolePolicy

 AWS Amplify attaches the `AmplifyGen3ServiceRolePolicy` policy to a service role that allows AWS Amplify to perform actions in your account on your behalf. Amplify assumes this role to validate the resources you connect to your app, deliver logs, manage custom domains, configure access control, and start deployments.

This policy grants only the permissions that Amplify needs to operate these features in your account.

 **Permissions details** 

This policy includes permissions to do the following:
- `s3` and `dsql` and `bedrock` – Validate the resources you connect through an integration. Amplify confirms that a target Amazon S3 bucket, Aurora DSQL cluster, or Amazon Bedrock model exists and is available before wiring it into your app.
- `logs` – Deliver application access logs and firewall logs for your environments. Amplify provisions the destination log group, sets its retention, registers the log delivery, and removes these resources when logging is disabled or the environment is deleted.
- `route53` – Serve your app from a custom domain. Amplify discovers or creates the hosted zone and manages the records needed to validate and route the domain, and removes them when the domain is removed.
- `sso` and `identitystore` – Put an environment behind IAM Identity Center sign-in. Amplify discovers your Identity Center instance and resolves your workforce admin group to configure the identity source.
- `amplifygen3` – Start a deployment when you push to a connected Git repository, and allow log delivery for your Amplify resources.

To view the permissions for this policy, see [AmplifyGen3ServiceRolePolicy](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmplifyGen3ServiceRolePolicy.html) in the *AWS Managed Policy Reference*.

Snippet taken from https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmplifyGen3ServiceRolePolicy.html

```json
{
  "Version" : "2012-10-17",
  "Statement" : [
    {
      "Sid" : "S3BucketValidation",
      "Effect" : "Allow",
      "Action" : [
        "s3:ListBucket"
      ],
      "Resource" : "arn:aws:s3:::*",
      "Condition" : {
        "StringEquals" : {
          "aws:ResourceAccount" : "${aws:PrincipalAccount}"
        }
      }
    },
    {
      "Sid" : "DsqlClusterValidation",
      "Effect" : "Allow",
      "Action" : [
        "dsql:GetCluster"
      ],
      "Resource" : "arn:aws:dsql:*:*:cluster/*"
    },
    {
      "Sid" : "BedrockModelDiscovery",
      "Effect" : "Allow",
      "Action" : [
        "bedrock:ListFoundationModels",
        "bedrock:ListInferenceProfiles"
      ],
      "Resource" : "*"
    },
    {
      "Sid" : "BedrockInferenceProfileRead",
      "Effect" : "Allow",
      "Action" : [
        "bedrock:GetInferenceProfile"
      ],
      "Resource" : "arn:aws:bedrock:*:*:inference-profile/*"
    },
    {
      "Sid" : "LogGroupProvisioning",
      "Effect" : "Allow",
      "Action" : [
        "logs:CreateLogGroup",
        "logs:PutRetentionPolicy"
      ],
      "Resource" : "arn:aws:logs:*:*:log-group:/aws/amplifygen3/*"
    },
    {
      "Sid" : "LogDeliveryManagement",
      "Effect" : "Allow",
      "Action" : [
        "logs:PutDeliverySource",
        "logs:PutDeliveryDestination",
        "logs:CreateDelivery",
        "logs:DeleteDelivery",
        "logs:DeleteDeliverySource",
        "logs:DeleteDeliveryDestination"
      ],
      "Resource" : [
        "arn:aws:logs:*:*:delivery:*",
        "arn:aws:logs:*:*:delivery-source:*",
        "arn:aws:logs:*:*:delivery-destination:*"
      ]
    },
    {
      "Sid" : "LogGroupResourcePolicyManagement",
      "Effect" : "Allow",
      "Action" : [
        "logs:DescribeLogGroups",
        "logs:DescribeResourcePolicies",
        "logs:PutResourcePolicy"
      ],
      "Resource" : "*"
    },
    {
      "Sid" : "VendedLogDelivery",
      "Effect" : "Allow",
      "Action" : [
        "amplifygen3:AllowVendedLogDeliveryForResource"
      ],
      "Resource" : "*"
    },
    {
      "Sid" : "LogDeliveryDescribe",
      "Effect" : "Allow",
      "Action" : [
        "logs:DescribeDeliveries"
      ],
      "Resource" : "*"
    },
    {
      "Sid" : "GitTriggeredDeployment",
      "Effect" : "Allow",
      "Action" : [
        "amplifygen3:CreateDeployment"
      ],
      "Resource" : "arn:aws:amplifygen3:*:*:app/*/environment/*"
    },
    {
      "Sid" : "IdcDiscovery",
      "Effect" : "Allow",
      "Action" : [
        "sso:ListInstances",
        "sso:DescribeInstance"
      ],
      "Resource" : "*"
    },
    {
      "Sid" : "IdcApplicationProvisioning",
      "Effect" : "Allow",
      "Action" : [
        "sso:CreateApplication"
      ],
      "Resource" : [
        "arn:aws:sso::*:application/*",
        "arn:aws:sso:::instance/*",
        "arn:aws:sso::aws:applicationProvider/amplifygen3"
      ],
      "Condition" : {
        "StringEquals" : {
          "aws:RequestTag/ManagedByAmplifyGen3" : "true"
        },
        "ForAllValues:StringEquals" : {
          "aws:TagKeys" : [
            "ManagedByAmplifyGen3"
          ]
        }
      }
    },
    {
      "Sid" : "IdcApplicationTagOnCreate",
      "Effect" : "Allow",
      "Action" : [
        "sso:TagResource"
      ],
      "Resource" : [
        "arn:aws:sso:::instance/*",
        "arn:aws:sso::aws:applicationProvider/amplifygen3"
      ],
      "Condition" : {
        "StringEquals" : {
          "aws:RequestTag/ManagedByAmplifyGen3" : "true"
        },
        "ForAllValues:StringEquals" : {
          "aws:TagKeys" : [
            "ManagedByAmplifyGen3"
          ]
        }
      }
    },
    {
      "Sid" : "IdcApplicationTagManagement",
      "Effect" : "Allow",
      "Action" : [
        "sso:TagResource"
      ],
      "Resource" : "arn:aws:sso::*:application/*",
      "Condition" : {
        "StringEquals" : {
          "aws:RequestTag/ManagedByAmplifyGen3" : "true",
          "aws:ResourceTag/ManagedByAmplifyGen3" : "true"
        },
        "ForAllValues:StringEquals" : {
          "aws:TagKeys" : [
            "ManagedByAmplifyGen3"
          ]
        }
      }
    },
    {
      "Sid" : "IdcApplicationConfigurationSameAccount",
      "Effect" : "Allow",
      "Action" : [
        "sso:PutApplicationAssignmentConfiguration",
        "sso:PutApplicationGrant",
        "sso:PutApplicationAuthenticationMethod",
        "sso:CreateApplicationAssignment",
        "sso:DeleteApplication"
      ],
      "Resource" : "arn:aws:sso::*:application/*",
      "Condition" : {
        "StringEquals" : {
          "aws:ResourceAccount" : "${aws:PrincipalAccount}",
          "aws:ResourceTag/ManagedByAmplifyGen3" : "true"
        }
      }
    },
    {
      "Sid" : "IdcApplicationConfigurationSameOrganization",
      "Effect" : "Allow",
      "Action" : [
        "sso:PutApplicationAssignmentConfiguration",
        "sso:PutApplicationGrant",
        "sso:PutApplicationAuthenticationMethod",
        "sso:CreateApplicationAssignment",
        "sso:DeleteApplication"
      ],
      "Resource" : "arn:aws:sso::*:application/*",
      "Condition" : {
        "StringEquals" : {
          "aws:ResourceOrgID" : "${aws:PrincipalOrgID}",
          "aws:ResourceTag/ManagedByAmplifyGen3" : "true"
        }
      }
    },
    {
      "Sid" : "IdcAdminGroupResolution",
      "Effect" : "Allow",
      "Action" : [
        "identitystore:GetGroupId"
      ],
      "Resource" : [
        "arn:aws:identitystore::*:identitystore/*",
        "arn:aws:identitystore:::group/*"
      ]
    },
    {
      "Sid" : "Route53HostedZoneDiscoveryAndCreation",
      "Effect" : "Allow",
      "Action" : [
        "route53:ListHostedZonesByName",
        "route53:CreateHostedZone"
      ],
      "Resource" : "*"
    },
    {
      "Sid" : "Route53HostedZoneRead",
      "Effect" : "Allow",
      "Action" : [
        "route53:GetHostedZone",
        "route53:ListResourceRecordSets"
      ],
      "Resource" : "arn:aws:route53:::hostedzone/*"
    },
    {
      "Sid" : "Route53RecordManagement",
      "Effect" : "Allow",
      "Action" : [
        "route53:ChangeResourceRecordSets"
      ],
      "Resource" : "arn:aws:route53:::hostedzone/*",
      "Condition" : {
        "ForAllValues:StringEquals" : {
          "route53:ChangeResourceRecordSetsRecordTypes" : [
            "A",
            "AAAA",
            "CNAME",
            "TXT"
          ]
        }
      }
    }
  ]
}
```

### AWS Amplify updates to AWS managed policies

View details about updates to AWS managed policies for AWS Amplify since this service began tracking these changes. For automatic alerts about changes to this page, subscribe to the RSS feed on the Document history page.

| Change | Description | Date | 
| --- | --- | --- | 
|  `AmplifyGen3ServiceRolePolicy` – New policy |  AWS Amplify added a new policy with the permissions required to validate integrations, deliver logs, manage custom domains, configure access control, and start deployments in your account. | November 25, 2026 | 
|  AWS Amplify started tracking changes |  AWS Amplify started tracking changes for its AWS managed policies. | November 25, 2026 | 

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/security-iam-awsmanpol.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/security-iam-awsmanpol.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Snippet taken from https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmplifyGen3ServiceRolePolicy.html (retrieved 2026-12-24): the source page has no code, so the policy document of `AmplifyGen3ServiceRolePolicy`, which the page links to for the permissions is borrowed.
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; the wording is unchanged.

## Related

- [README](./README.md)
- [Identity and access management for AWS Amplify](./security-iam.md)
- [Backend identity and access management](./security_iam_backend.md)
