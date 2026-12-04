---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies-temporary-delegation.html
---

# IAM temporary delegation

## Signature / Usage

### Overview

Temporary delegation accelerates onboarding and simplifies management for products from Amazon and AWS Partners that integrate with your AWS accounts. Instead of manually configuring multiple AWS services, you can delegate temporary, limited permissions that allow the product provider to complete setup tasks on your behalf in minutes through automated deployment workflows. You maintain administrative control with approval requirements and permission boundaries, while product provider permissions automatically expire after the approved duration with no manual cleanup required. If the product requires persistent access for ongoing operations, the provider can use temporary delegation to create an IAM role with a permission boundary that defines the role's maximum permissions. All product provider activity is tracked through AWS CloudTrail for compliance and security monitoring.

To work with temporary delegation requests, you can [initiate a request](https://docs.aws.amazon.com/IAM/latest/UserGuide/temporary-delegation-initiate-request.html) and [review requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/temporary-delegation-review-requests.html). For more information about monitoring, see [notifications](https://docs.aws.amazon.com/IAM/latest/UserGuide/temporary-delegation-notifications.html) and [CloudTrail logging](https://docs.aws.amazon.com/IAM/latest/UserGuide/temporary-delegation-cloudtrail.html).

> [!NOTE]
> Temporary delegation requests can only be created by Amazon products and qualified AWS Partners that have completed the feature onboarding process. Customers review and approve these requests but cannot create them directly. If you are an AWS Partner looking to integrate IAM temporary delegation into your product, see the [Partner Integration Guide](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies-temporary-delegation-partner-guide.html) for onboarding and integration instructions.

### How temporary delegation works

Temporary delegation enables Amazon and AWS Partners to request temporary, limited access to your account. Upon your approval, they can use delegated permissions to take actions on your behalf. Delegation requests define specific permissions to AWS services and actions that the product provider needs to deploy or configure resources in your AWS account. These permissions are only available for a limited time and automatically expire after the duration specified in the request.

> [!NOTE]
> The maximum duration for delegated access is 12 hours. However, root users can only approve delegation requests with a duration of 4 hours or less. If a request specifies more than 4 hours, you must use a non-root identity to approve the request. For details, see [Permission simulation beta capability](https://docs.aws.amazon.com/IAM/latest/UserGuide/temporary-delegation-initiate-request.html#temporary-delegation-permission-simulation).

For ongoing tasks, such as reading from an Amazon S3 bucket, delegation requests can include the creation of an IAM role that allows continued access to resources and actions after the temporary access expires. Product providers must attach a permission boundary to any IAM role created through temporary delegation. Permission boundaries limit a role's maximum permissions but do not grant permissions on their own. You can review the permission boundary as part of the request before approving it. For details, see [Permissions boundaries](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_boundaries.html).

The process works as follows:

1. You log in to an Amazon or AWS Partner product to integrate it with your AWS environment.

1. The product provider initiates a delegation request on your behalf and redirects you to the AWS Management Console.

1. You review the requested permissions and determine whether to approve, deny, or forward the request to your administrator.

1. After you or your administrator approves the request, the product provider can obtain approver's temporary credentials to perform the required tasks.

1. Product provider access automatically expires after the specified time period. However, any IAM role created through the temporary delegation request persists beyond this period, allowing the product provider to continue accessing resources and actions for ongoing management tasks.

> [!NOTE]
> You can only delegate permissions to a product provider if you have permissions to the services and actions included in the temporary delegation request. If you don't have access to the requested services and actions, the product provider does not receive these permissions when you approve the request.

If the permission check shows it is likely to succeed, you can approve the temporary delegation request and continue with the workflow.

If the permission check shows that you might not have sufficient permissions, forward the request to your administrator for approval. We recommend notifying your administrator about this request using your preferred method such as an email or a ticket.

After your administrator approves the request, what happens next depends on the product provider's configuration:

- If the product provider requested immediate access, they automatically receive temporary permissions and the access duration begins.
- If the product provider requested release by the owner (initial recipient), you must return to the request to explicitly share temporary account access before the access duration begins. Product providers typically use this option when they need additional input from you, such as resource selection or configuration details, to complete the required task.

### Managing Permissions for Delegation Requests

Administrators can grant IAM principals permissions to manage delegation requests from product providers. This is useful when you want to delegate approval authority to specific users or teams in your organization, or when you need to control who can perform specific actions on delegation requests.

The IAM permissions available for managing delegation requests are listed in the Options / Props section.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/temporary-delegation-policy-templates.html

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "s3:GetObject",
                "s3:PutObject"
            ],
            "Resource": "arn:aws:s3:::@{bucketName}/*"
        }
    ]
}
```

## Options / Props

The following IAM permissions are available for managing delegation requests:

| Permission | Description | 
| --- | --- | 
| iam:AssociateDelegationRequest | Associate an unassigned delegation request with your AWS account | 
| iam:GetDelegationRequest | View details of a delegation request | 
| iam:UpdateDelegationRequest | Forward a delegation request to an administrator for approval | 
| iam:AcceptDelegationRequest | Approve a delegation request | 
| iam:SendDelegationToken | Release the exchange token to the product provider after approval | 
| iam:RejectDelegationRequest | Reject a delegation request | 
| iam:ListDelegationRequests | List delegation requests for your account | 

> [!NOTE]
> By default, IAM principals who initiate a delegation request are automatically granted permissions to manage that specific request. They can associate it with their account, view request details, reject a request, forward it to an administrator for approval, release the exchange token to the product provider after admin approval, and list delegation requests that they own.

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies-temporary-delegation.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies-temporary-delegation.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/temporary-delegation-policy-templates.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page describes the temporary permissions a product provider receives, and the borrowed policy template shows how such permissions are defined.
- The workflow diagram of the source page is not reproduced; the text that describes the workflow is kept as in the source.

## Related

- [access-management](./README.md)
- [Initiate a temporary delegation request](./temporary-delegation-initiate-request.md)
