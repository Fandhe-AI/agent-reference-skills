---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/security-iam-awsmanpol.html
---

# AWS managed policies for AWS Identity and Access Management, IAM Access Analyzer, and account access manager

## Signature / Usage

An AWS managed policy is a standalone policy that is created and administered by AWS. AWS managed policies are designed to provide permissions for many common use cases so that you can start assigning permissions to users, groups, and roles.

Keep in mind that AWS managed policies might not grant least-privilege permissions for your specific use cases because they're available for all AWS customers to use. We recommend that you reduce permissions further by defining [customer managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html#customer-managed-policies) that are specific to your use cases.

You cannot change the permissions defined in AWS managed policies. If AWS updates the permissions defined in an AWS managed policy, the update affects all principal identities (users, groups, and roles) that the policy is attached to. AWS is most likely to update an AWS managed policy when a new AWS service is launched or new API operations become available for existing services.

For more information, see [AWS managed policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_managed-vs-inline.html#aws-managed-policies) in the *IAM User Guide*.

### IAMReadOnlyAccess

Use the `IAMReadOnlyAccess` managed policy to allow read only access to IAM resources. This policy grants permission to get and list all IAM resources. It allows viewing details and activity reports for users, groups, roles, policies, identity providers, and MFA devices. It does not include the ability to create or delete resources or access to IAM Access Analyzer resources. View the [policy](https://console.aws.amazon.com/iam/home#policies/arn:aws:iam::aws:policy/IAMReadOnlyAccess) for the full list of services and actions supported by this policy.

### IAMUserChangePassword

Use the `IAMUserChangePassword` managed policy to allow IAM users to change their password.

You configure your IAM **Account settings** and the **Password policy** to allow IAM users to change their IAM account password. When you allow this action, IAM applies the permissions at the account level for all users; it does not attach a permissions policy to each user individually. The `IAMUserChangePassword` managed policy is a separate AWS managed policy that you can attach yourself to limit which users can change their own passwords.

To view the JSON policy, see [IAMUserChangePassword](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/IAMUserChangePassword.html) in the AWS Managed Policy Reference Guide.

### IAMAccessAnalyzerFullAccess

Use the `IAMAccessAnalyzerFullAccess` AWS managed policy to allow your administrators to access IAM Access Analyzer.

#### Permissions groupings

This policy is grouped into statements based on the set of permissions provided.
- **IAM Access Analyzer** – Allows full administrative permissions to all resources in IAM Access Analyzer.
- **Create service linked role** – Allows the administrator to create a [service-linked role](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-using-service-linked-roles.html), which allows IAM Access Analyzer to analyze resources in other services on your behalf. This permission allows creating the service-linked role only for use by IAM Access Analyzer.
- **AWS Organizations** – Allows administrators to use IAM Access Analyzer for an organization in AWS Organizations. After [enabling trusted access](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html) for IAM Access Analyzer in AWS Organizations, members of the management account can view findings across their organization.

##### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "access-analyzer:*"
      ],
      "Resource": "*"
    },
    {
      "Effect": "Allow",
      "Action": "iam:CreateServiceLinkedRole",
      "Resource": "*",
      "Condition": {
        "StringEquals": {
          "iam:AWSServiceName": "access-analyzer.amazonaws.com"
        }
      }
    },
    {
      "Effect": "Allow",
      "Action": [
        "organizations:DescribeAccount",
        "organizations:DescribeOrganization",
        "organizations:DescribeOrganizationalUnit",
        "organizations:ListAccounts",
        "organizations:ListAccountsForParent",
        "organizations:ListAWSServiceAccessForOrganization",
        "organizations:ListChildren",
        "organizations:ListDelegatedAdministrators",
        "organizations:ListOrganizationalUnitsForParent",
        "organizations:ListParents",
        "organizations:ListRoots"
      ],
      "Resource": "*"
    }
  ]
}
```

### IAMAccessAnalyzerReadOnlyAccess

Use the `IAMAccessAnalyzerReadOnlyAccess` AWS managed policy to allow read-only access to IAM Access Analyzer.

To also allow read-only access to IAM Access Analyzer for AWS Organizations, create a customer managed policy that allows the Describe and List actions from the [IAMAccessAnalyzerFullAccess](https://docs.aws.amazon.com/IAM/latest/UserGuide/security-iam-awsmanpol.html#security-iam-awsmanpol-IAMAccessAnalyzerFullAccess) AWS managed policy.

#### Service-level permissions

This policy provides read-only access to IAM Access Analyzer. No other service permissions are included in this policy.

##### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "IAMAccessAnalyzerReadOnlyAccess",
      "Effect": "Allow",
      "Action": [
        "access-analyzer:CheckAccessNotGranted",
        "access-analyzer:CheckNoNewAccess",
        "access-analyzer:Get*",
        "access-analyzer:List*",
        "access-analyzer:ValidatePolicy"
      ],
      "Resource": "*"
    }
  ]
}
```

### AccessAnalyzerServiceRolePolicy

You can't attach AccessAnalyzerServiceRolePolicy to your IAM entities. This policy is attached to a service-linked role that allows IAM Access Analyzer to perform actions on your behalf. For more information, see [Using service-linked roles for AWS Identity and Access Management and Access Analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-using-service-linked-roles.html).

#### Permissions groupings

This policy allows access to IAM Access Analyzer to analyze resource metadata from multiple AWS services.
- **Amazon DynamoDB** – Allows permissions to view DynamoDB streams and tables.
- **Amazon Elastic Compute Cloud** – Allows permissions to describe IP addresses, snapshots, and VPCs.
- **Amazon Elastic Container Registry** – Allows permissions to describe image repositories, retrieve account settings, and retrieve registry and repository policies.
- **Amazon Elastic File System** – Allows permissions to view the description of an Amazon EFS file system and view the resource-level policy for an Amazon EFS file system.
- **AWS Identity and Access Management** – Allows permissions to retrieve information about a specified role and list the IAM roles that have a specified path prefix. Allows permissions to retrieve information about users, IAM groups, login profiles, access keys, and service last accessed data.
- **AWS Key Management Service** – Allows permissions to view detailed information about an KMS key and its key policies and grants.
- **AWS Lambda** – Allows permissions to view information about Lambda aliases, functions, layers, and aliases.
- **AWS Organizations** – Allows permissions to AWS Organizations and allows the creation of an analyzer within the AWS organization as the zone of trust.
- **Amazon Relational Database Service** – Allows permissions to view detailed information about Amazon RDS DB snapshots and Amazon RDS DB cluster snapshots.
- **Amazon Simple Storage Service** – Allows permissions to view detailed information about Amazon S3 access points, buckets, Amazon S3 directory bucket access points, and directory buckets.
- **AWS Secrets Manager** – Allows permissions to view detailed information about secrets and resource policies attached to secrets.
- **Amazon Simple Notification Service** – Allows permissions to view detailed information about a topic.
- **Amazon Simple Queue Service** – Allows permissions to view detailed information about specified queues.

To view the JSON policy, see [AccessAnalyzerServiceRolePolicy](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AccessAnalyzerServiceRolePolicy.html) in the AWS Managed Policy Reference Guide.

### IAMAuditRootUserCredentials

Use the `IAMAuditRootUserCredentials` AWS managed policy to scope down permissions when you [perform a privileged task on an AWS Organizations member account](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user-privileged-task.html) to audit root user credential status of a member account. You can list or get individual root user credential information like:
- Whether there is a root user password
- If the root user has an access key and when it was last used
- If the root user has associated signing certificates
- The root user associated MFA devices
- List of the consolidated root user credential status

You can't attach `IAMAuditRootUserCredentials` to your IAM entities. This policy is attached to [AssumeRoot](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoot.html) to perform privileged tasks on a member account in your organization. For more information, see [Centrally manage root access for member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#id_root-user-access-management).

#### JSON

```json
{
   "Version":"2012-10-17",
   "Statement": [
      {
         "Sid": "DenyAllOtherActionsOnAnyResource",
         "NotAction": [
            "iam:ListAccessKeys",
            "iam:ListSigningCertificates",
            "iam:GetLoginProfile",
            "iam:ListMFADevices",
            "iam:GetAccountSummary",
            "iam:GetUser",
            "iam:GetAccessKeyLastUsed"  
         ],
         "Effect": "Deny",
         "Resource": "*"
      },
      {
         "Sid": "DenyAuditingCredentialsOnNonRootUserResource",
         "Action": [
            "iam:ListAccessKeys",
            "iam:ListSigningCertificates",
            "iam:GetLoginProfile",
            "iam:ListMFADevices" ,
            "iam:GetUser",
            "iam:GetAccessKeyLastUsed"     
         ],
         "Effect": "Deny",
         "NotResource": "arn:aws:iam::*:root"
      } 
   ]
}
```

#### Permissions groupings

This policy is grouped into statements based on the set of permissions provided.
- **DenyAllOtherActionsOnAnyResource** – Denies all actions other than those listed in `NotAction`, on all resources (the listed actions are excluded from this Deny).
- **DenyAuditingCredentialsOnNonRootUserResource** – Denies access to credentials for all non-root user resources.

### IAMCreateRootUserPassword

Use the `IAMCreateRootUserPassword` AWS managed policy to scope down permissions when you [perform a privileged task on an AWS Organizations member account](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user-privileged-task.html) to allow password recovery for a member account with no root user credentials.

You can't attach `IAMCreateRootUserPassword` to your IAM entities. This policy is attached to [AssumeRoot](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoot.html) to perform privileged tasks on a member account in your organization. For more information, see [Centrally manage root access for member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#id_root-user-access-management).

#### JSON

```json
{
   "Version":"2012-10-17",
   "Statement": [
      {
         "Sid": "DenyAllOtherActionsOnAnyResource",
         "NotAction": [
            "iam:CreateLoginProfile",
            "iam:GetLoginProfile"
         ],
         "Effect": "Deny",
         "Resource": "*"
      },
      {
         "Sid": "DenyCreatingPasswordOnNonRootUserResource",
         "Action": [
            "iam:CreateLoginProfile",
            "iam:GetLoginProfile"   
         ],
         "Effect": "Deny",
         "NotResource": "arn:aws:iam::*:root"
      }
   ]
}
```

#### Permissions groupings

This policy is grouped into statements based on the set of permissions provided.
- **DenyAllOtherActionsOnAnyResource** – Denies all actions other than those listed in `NotAction`, on all resources (the listed actions are excluded from this Deny).
- **DenyCreatingPasswordOnNonRootUserResource** – Denies access to get or create a password for all non-root user resources.

### IAMDeleteRootUserCredentials

Use the `IAMDeleteRootUserCredentials` AWS managed policy to scope down permissions when you [perform a privileged task on an AWS Organizations member account](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user-privileged-task.html) to remove root user credentials including password, access keys, signing certificates, and deactivating MFA. Additional permissions are required for this privileged action, so you can view last used credential information, verify last used information for the member account root user, and list permissions for all root user credentials to be deleted.

You can't attach `IAMDeleteRootUserCredentials` to your IAM entities. This policy is attached to [AssumeRoot](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoot.html) to perform privileged tasks on a member account in your organization. For more information, see [Centrally manage root access for member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#id_root-user-access-management).

#### JSON

```json
{
	"Version":"2012-10-17",
	"Statement": [
		{
			"Sid": "DenyAllOtherActionsOnAnyResource",
			"Effect": "Deny",
			"NotAction": [
				"iam:DeleteAccessKey",
				"iam:DeleteSigningCertificate",
				"iam:DeleteLoginProfile",
				"iam:DeactivateMFADevice",
				"iam:ListAccessKeys",
				"iam:ListSigningCertificates",
				"iam:GetLoginProfile",
				"iam:ListMFADevices",
				"iam:GetUser",
				"iam:GetAccessKeyLastUsed"
			],
						  
			"Resource": "*"
		},
		{
			"Sid": "DenyDeletingRootUserCredentialsOnNonRootUserResource",
			"Effect": "Deny",
			"Action": [
				"iam:DeleteAccessKey",
				"iam:DeleteSigningCertificate",
				"iam:DeleteLoginProfile",
				"iam:DeactivateMFADevice",
				"iam:ListAccessKeys",
				"iam:ListSigningCertificates",
				"iam:GetLoginProfile",
				"iam:ListMFADevices",
				"iam:GetUser",
				"iam:GetAccessKeyLastUsed"
			],
						  
			"NotResource": "arn:aws:iam::*:root"
		}
	]
}
```

#### Permissions groupings

This policy is grouped into statements based on the set of permissions provided.
- **DenyAllOtherActionsOnAnyResource** – Denies all actions other than those listed in `NotAction`, on all resources (the listed actions are excluded from this Deny).
- **DenyDeletingRootUserCredentialsOnNonRootUserResource** – Denies access to get or delete credentials for all non-root user resources.

### S3UnlockBucketPolicy

Use the `S3UnlockBucketPolicy` AWS managed policy to scope down permissions when you [perform a privileged task on an AWS Organizations member account](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user-privileged-task.html) to remove a misconfigured bucket policy that denies all principals from accessing an Amazon S3 bucket.

You can't attach `S3UnlockBucketPolicy` to your IAM entities. This policy is attached to [AssumeRoot](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoot.html) to perform privileged tasks on a member account in your organization. For more information, see [Centrally manage root access for member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#id_root-user-access-management).

#### JSON

```json
{
   "Version":"2012-10-17",
   "Statement": [
      {
         "Sid": "DenyAllOtherActionsOnAnyResource",
         "NotAction": [
            "s3:DeleteBucketPolicy",
            "s3:PutBucketPolicy",
            "s3:GetBucketPolicy",
            "s3:ListAllMyBuckets"
         ],
         "Effect": "Deny",
         "Resource": "*"
      },
      {
         "Sid": "DenyManagingBucketPolicyForNonRootCallers",
         "Action": [
            "s3:DeleteBucketPolicy",
            "s3:PutBucketPolicy",
            "s3:GetBucketPolicy",
            "s3:ListAllMyBuckets"
         ],
         "Effect": "Deny",
         "Resource": "*",
         "Condition" : {
            "ArnNotLike" : {
               "aws:PrincipalArn" : "arn:aws:iam::*:root"
            }
         }
      }
   ]
}
```

#### Permissions groupings

This policy is grouped into statements based on the set of permissions provided.
- **DenyAllOtherActionsOnAnyResource** – Denies all actions other than those listed in `NotAction`, on all resources (the listed actions are excluded from this Deny).
- **DenyManagingBucketPolicyForNonRootCallers** – Denies the listed S3 actions when `aws:PrincipalArn` does not match the root ARN (`arn:aws:iam::*:root`), i.e. when the caller is not the root user (`Resource` is `*`).

### SQSUnlockQueuePolicy

Use the `SQSUnlockQueuePolicy` AWS managed policy to scope down permissions when you [perform a privileged task on an AWS Organizations member account](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user-privileged-task.html) to delete an Amazon Simple Queue Service resource-based policy that denies all principals from accessing an Amazon SQS queue.

You can't attach `SQSUnlockQueuePolicy` to your IAM entities. This policy is attached to [AssumeRoot](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoot.html) to perform privileged tasks on a member account in your organization. For more information, see [Centrally manage root access for member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#id_root-user-access-management).

#### Permissions groupings

This policy is grouped into statements based on the set of permissions provided.
- **DenyAllOtherActionsOnAnyResource** – Denies all actions other than those listed in `NotAction`, on all resources (the listed actions are excluded from this Deny).
- **DenyGettingQueueAttributesOnNonOwnQueue** – Denies access to Amazon SQS queue attributes for queues owned by another account.
- **DenyActionsForNonRootUser** – Denies Amazon SQS actions for callers other than the root user (a caller restriction, separate from the queue-ownership restriction above).

### AccountAccessManagerServiceRolePolicy

You can't attach `AccountAccessManagerServiceRolePolicy` to your IAM entities. This policy is attached to a service-linked role that allows [account access manager](https://docs.aws.amazon.com/IAM/latest/UserGuide/account-access-manager.html) to perform actions on your behalf. For more information, see [Security in account access manager](https://docs.aws.amazon.com/IAM/latest/UserGuide/aam-security.html).

#### Service-level permissions

This policy allows account access manager to retrieve information about your Organizations accounts to maintain accurate account membership for access management. Account access manager uses these permissions to detect when accounts leave your organization, verify whether trusted service access is enabled, and confirm account status before managing entitlements.
- **AWS Organizations** – Allows permissions to list accounts in the organization, verify whether trusted service access is enabled, and describe account status.

To view the JSON policy, see [AccountAccessManagerServiceRolePolicy](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AccountAccessManagerServiceRolePolicy.html) in the *AWS Managed Policy Reference Guide*.

### IAMCredentialBrokerFullAccess

Use the `IAMCredentialBrokerFullAccess` AWS managed policy to allow full access to manage [IAM Credential Broker](https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-broker.html) resources and retrieve credentials, including permissions for the AWS services that are used on your behalf.

#### Permissions groupings
- **IAM Credential Broker** – Allows all IAM Credential Broker actions on all resources.
- **AWS Secrets Manager** – Allows managing and retrieving secrets that IAM Credential Broker created for you.
- **AWS KMS** – Allows IAM Credential Broker to use customer managed AWS KMS keys to encrypt, decrypt, and re-encrypt the credentials that are securely stored within IAM Credential Broker.
- **IAM Identity Center** – Allows IAM Credential Broker, when it acts on your behalf, to manage the IAM Identity Center application if you choose IAM Identity Center as the subject token source for the on-behalf-of flow.

To view the JSON policy, see [IAMCredentialBrokerFullAccess](https://docs.aws.amazon.com/aws-managed-policy/latest/reference/IAMCredentialBrokerFullAccess.html) in the *AWS Managed Policy Reference Guide*.

## Options / Props

### IAM, IAM Access Analyzer and account access manager updates to AWS managed policies

View details about updates to IAM and AWS managed policies since the service began tracking these changes. For automatic alerts about changes to this page, subscribe to the RSS feed on the IAM and IAM Access Analyzer Document history pages.

| Change | Description | Date |
| --- | --- | --- |
| [IAMCredentialBrokerFullAccess](https://console.aws.amazon.com/iam/home#policies/IAMCredentialBrokerFullAccess) – Added managed policy | IAM Credential Broker added a managed policy that provides full access to manage resources and retrieve credentials. | November 29, 2026 |
| AccountAccessManagerServiceRolePolicy – Added managed policy | Account access manager added a service-linked role policy that allows the service to retrieve information about your Organizations accounts. | July 31, 2026 |
| [IAMUserChangePassword](https://console.aws.amazon.com/iam/home#policies/IAMUserChangePassword) – Added permissions | IAM added permissions to IAMUserChangePassword to allow users specified within a path. | May 28, 2025 |
| [AccessAnalyzerServiceRolePolicy](https://console.aws.amazon.com/iam/home#policies/AccessAnalyzerServiceRolePolicy) – Added permissions | IAM Access Analyzer added iam:GetAccountAuthorizationDetails to the service-level permissions of AccessAnalyzerServiceRolePolicy. | May 12, 2025 |
| [AccessAnalyzerServiceRolePolicy](https://console.aws.amazon.com/iam/home#policies/AccessAnalyzerServiceRolePolicy) – Added permissions | IAM Access Analyzer added support for Amazon S3 directory bucket access points to the service-level permissions of AccessAnalyzerServiceRolePolicy. | March 31, 2025 |
| [IAMDeleteRootUserCredentials](https://console.aws.amazon.com/iam/home#policies/IAMDeleteRootUserCredentials) – Removed permissions | IAM removed the iam:DeleteVirtualMFADevice permission from the managed policy. | January 7, 2025 |
| [AccessAnalyzerServiceRolePolicy](https://console.aws.amazon.com/iam/home#policies/AccessAnalyzerServiceRolePolicy) – Added permissions | IAM Access Analyzer added support for permission to retrieve information about Amazon ECR account settings and registry policies to the service-level permissions of AccessAnalyzerServiceRolePolicy.  | December 10, 2024 |
| [IAMAuditRootUserCredentials](https://console.aws.amazon.com/iam/home#policies/IAMAuditRootUserCredentials) – Added managed policy | IAM added managed policies for [Centrally manage root access for member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#id_root-user-access-management) to scope privileged tasks you can perform on AWS Organizations member accounts. | November 14, 2024 |
| [IAMCreateRootUserPassword](https://console.aws.amazon.com/iam/home#policies/IAMCreateRootUserPassword) – Added managed policy | IAM added managed policies for [Centrally manage root access for member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#id_root-user-access-management) to scope privileged tasks you can perform on AWS Organizations member accounts. | November 14, 2024 |
| [IAMDeleteRootUserCredentials](https://console.aws.amazon.com/iam/home#policies/IAMDeleteRootUserCredentials) – Added managed policy | IAM added managed policies for [Centrally manage root access for member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#id_root-user-access-management) to scope privileged tasks you can perform on AWS Organizations member accounts. | November 14, 2024 |
| [S3UnlockBucketPolicy](https://console.aws.amazon.com/iam/home#policies/S3UnlockBucketPolicy) – Added managed policy | IAM added managed policies for [Centrally manage root access for member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#id_root-user-access-management) to scope privileged tasks you can perform on AWS Organizations member accounts. | November 14, 2024 |
| [SQSUnlockQueuePolicy](https://console.aws.amazon.com/iam/home#policies/SQSUnlockQueuePolicy) – Added managed policy | IAM added managed policies for [Centrally manage root access for member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#id_root-user-access-management) to scope privileged tasks you can perform on AWS Organizations member accounts. | November 14, 2024 |
| [AccessAnalyzerServiceRolePolicy](https://console.aws.amazon.com/iam/home#policies/AccessAnalyzerServiceRolePolicy) – Added permissions | IAM Access Analyzer added support for permission to retrieve information about IAM user and role tags to the service-level permissions of AccessAnalyzerServiceRolePolicy.  | October 29, 2024 |
| [AccessAnalyzerServiceRolePolicy](https://console.aws.amazon.com/iam/home#policies/AccessAnalyzerServiceRolePolicy) – Added permissions | IAM Access Analyzer added support for permission to retrieve information about IAM user and role policies to the service-level permissions of AccessAnalyzerServiceRolePolicy.  | May 30, 2024 |
| [AccessAnalyzerServiceRolePolicy](https://console.aws.amazon.com/iam/home#policies/AccessAnalyzerServiceRolePolicy) – Added permissions | IAM Access Analyzer added support for permission to retrieve the current state of the block public access for Amazon EC2 snapshots to the service-level permissions of AccessAnalyzerServiceRolePolicy.  | January 23, 2024 |
| [AccessAnalyzerServiceRolePolicy](https://console.aws.amazon.com/iam/home#policies/AccessAnalyzerServiceRolePolicy) – Added permissions | IAM Access Analyzer added support for DynamoDB streams and tables to the service-level permissions of AccessAnalyzerServiceRolePolicy.  | January 11, 2024 |
| [AccessAnalyzerServiceRolePolicy](https://console.aws.amazon.com/iam/home#policies/AccessAnalyzerServiceRolePolicy) – Added permissions | IAM Access Analyzer added support for Amazon S3 directory buckets to the service-level permissions of AccessAnalyzerServiceRolePolicy.  | December 1, 2023 |
| [IAMAccessAnalyzerReadOnlyAccess](https://docs.aws.amazon.com/IAM/latest/UserGuide/security-iam-awsmanpol.html#security-iam-awsmanpol-IAMAccessAnalyzerReadOnlyAccess) – Added permissions | IAM Access Analyzer added permissions to allow you to check whether updates to your policies grant additional access.<br />This permission is required by IAM Access Analyzer to perform policy checks on your policies. | November 26, 2023 |
| [AccessAnalyzerServiceRolePolicy](https://console.aws.amazon.com/iam/home#policies/AccessAnalyzerServiceRolePolicy) – Added permissions | IAM Access Analyzer added IAM actions to the service-level permissions of AccessAnalyzerServiceRolePolicy to support the following actions: +  Listing entities for a policy <br />+  Generating service last accessed details <br />+  Listing access key information  | November 26, 2023 |
| [AccessAnalyzerServiceRolePolicy](https://console.aws.amazon.com/iam/home#policies/AccessAnalyzerServiceRolePolicy) – Added permissions | IAM Access Analyzer added support for the following resource types to the service-level permissions of AccessAnalyzerServiceRolePolicy: +  Amazon EBS volume snapshots <br />+  Amazon ECR repositories <br />+  Amazon EFS file systems <br />+  Amazon RDS DB snapshots <br />+  Amazon RDS DB cluster snapshots <br />+  Amazon SNS topics   | October 25, 2022 |
| [AccessAnalyzerServiceRolePolicy](https://console.aws.amazon.com/iam/home#policies/AccessAnalyzerServiceRolePolicy) – Added permissions | IAM Access Analyzer added the lambda:GetFunctionUrlConfig action to the service-level permissions of AccessAnalyzerServiceRolePolicy. | April 6, 2022 |
| [AccessAnalyzerServiceRolePolicy](https://console.aws.amazon.com/iam/home#policies/AccessAnalyzerServiceRolePolicy) – Added permissions | IAM Access Analyzer added new Amazon S3 actions to analyze metadata associated with multi-region access points. | September 2, 2021 |
| [IAMAccessAnalyzerReadOnlyAccess](https://docs.aws.amazon.com/IAM/latest/UserGuide/security-iam-awsmanpol.html#security-iam-awsmanpol-IAMAccessAnalyzerReadOnlyAccess) – Added permissions | IAM Access Analyzer added a new action to grant `ValidatePolicy` permissions to allow you to use the policy checks for validation.<br />This permission is required by IAM Access Analyzer to perform policy checks on your policies. | March 16, 2021 |
| IAM Access Analyzer started tracking changes | IAM Access Analyzer started tracking changes for its AWS managed policies. | March 1, 2021 |

## Notes

- Source wording (corrected here): the source says IAM attaches `IAMUserChangePassword` to each user when you allow password changes in the account Password policy. The IAM password policy page (`references/identities/id-credentials-passwords-account-policy.md`) states that this option does not attach a permissions policy to each user; IAM applies the permissions at the account level. Account-setting permission and attaching the managed policy are separate mechanisms.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/security-iam-awsmanpol.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/security-iam-awsmanpol.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: the six JSON policies are transcriptions of published AWS managed policies and include broad statements (`"Resource": "*"`, `access-analyzer:*`, `arn:aws:iam::*:root`). Distinguish two cases: the Allow statements of `IAMAccessAnalyzer*`-type policies can be narrowed in a customer managed policy, but the root-task policies (`IAMAuditRootUserCredentials`, `IAMCreateRootUserPassword`, `IAMDeleteRootUserCredentials`, `S3UnlockBucketPolicy`, `SQSUnlockQueuePolicy`) are Deny-only session policies whose `Resource` / `NotAction` / `NotResource` scope must not be narrowed or replaced. The `TaskPolicyArn` of `sts:AssumeRoot` must be the specified AWS managed policy and cannot be swapped for a customer managed policy (see `references/api/sts/operations-1.md`).
- Source wording (verbatim original, corrected here): the source's "Permissions groupings" lines for `DenyAllOtherActionsOnAnyResource` read "Denies access to ... for all resources", which inverts the meaning of `NotAction`. A `NotAction` Deny denies every action other than those listed; the listed actions are excluded from the Deny. The bullets above state this meaning.
- In the IAM root-task policies (`IAMAuditRootUserCredentials`, `IAMCreateRootUserPassword`, `IAMDeleteRootUserCredentials`), the second Deny statement uses `NotResource: arn:aws:iam::*:root`, so it denies the listed actions on resources other than the root user. The source's "non-root user resources" wording is kept only in the statement names.
- `S3UnlockBucketPolicy` differs: its second Deny statement (`DenyManagingBucketPolicyForNonRootCallers`) has `"Resource": "*"` and an `ArnNotLike` condition on `aws:PrincipalArn` (`arn:aws:iam::*:root`), so it denies the listed S3 actions to any caller whose principal ARN does not match the root ARN. It is a caller restriction, not a resource restriction and not a `NotResource` statement.
- `SQSUnlockQueuePolicy` is not generalized to the `NotResource: arn:aws:iam::*:root` pattern: `DenyGettingQueueAttributesOnNonOwnQueue` restricts queue attributes of queues owned by another account, and `DenyActionsForNonRootUser` is the separate non-root caller restriction. The page does not reproduce the SQS JSON; see the AWS Managed Policy Reference Guide for exact conditions.

## Related

- [security](./README.md)
- [AWS security credentials](./security-creds.md)
- [Perform a privileged task on an AWS Organizations member account](../identities/id-root-user-privileged-task.md)
- [Logging IAM and AWS STS API calls with AWS CloudTrail](./cloudtrail-integration.md)
- [AWS managed policies for account access manager](../account-access-manager/aam-security-iam-awsmanpol.md)
