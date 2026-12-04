---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-custom-policy-checks.html
---

# Validate policies with IAM Access Analyzer custom policy checks

## Signature / Usage

You can use custom policy checks to check for new access based on your security standards. A charge is associated with each check for new access. For more details about pricing, see [IAM Access Analyzer pricing](https://aws.amazon.com/iam/access-analyzer/pricing).

### Validating policies with custom policy checks (console)

As an optional step, you can run a custom policy check when editing a policy in the JSON policy editor in the IAM console. You can check whether the updated policy grants new access compared to the existing version.

**To check for new access when editing IAM JSON policies**

1. Sign in to the AWS Management Console and open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. In the navigation pane on the left, choose **Policies**.

1. In the list of policies, choose the policy name of the policy that you want to edit. You can use the search box to filter the list of policies.

1. Choose the **Permissions** tab, and then choose **Edit**.

1. Choose the **JSON** option and make updates to your policy.

1. In the policy validation pane below the policy, choose the **Check for new access** tab and then choose **Check policy**. If the modified permissions grant new access, the statement will be highlighted in the policy validation pane.

1. If you don't intend to grant new access, update the policy statement and choose **Check policy** until no new access is detected.

   > [!NOTE]
   > A charge is associated with each check for new access. For more details about pricing, see [IAM Access Analyzer pricing](https://aws.amazon.com/iam/access-analyzer/pricing).

1. Choose **Next**.

1. On the **Review and save** page, review **Permissions defined in this policy** and then choose **Save changes**.

### Validating policies with custom policy checks (AWS CLI or API)

You can run IAM Access Analyzer custom policy checks from the AWS CLI or the IAM Access Analyzer API.

#### To run IAM Access Analyzer custom policy checks (AWS CLI)
- To check whether new access is allowed for an updated policy when compared to the existing policy, run the following command: [check-no-new-access](https://docs.aws.amazon.com/cli/latest/reference/accessanalyzer/check-no-new-access.html)
- To check whether the specified access isn't allowed by a policy, run the following command: [check-access-not-granted](https://docs.aws.amazon.com/cli/latest/reference/accessanalyzer/check-access-not-granted.html)
- To check whether a resource policy can grant public access to a specified resource type, run the following command: [check-no-public-access](https://docs.aws.amazon.com/cli/latest/reference/accessanalyzer/check-no-public-access.html)

#### To run IAM Access Analyzer custom policy checks (API)
- To check whether new access is allowed for an updated policy when compared to the existing policy, use the [CheckNoNewAccess](https://docs.aws.amazon.com/access-analyzer/latest/APIReference/API_CheckNoNewAccess.html) API operation.
- To check whether the specified access isn't allowed by a policy, use the [CheckAccessNotGranted](https://docs.aws.amazon.com/access-analyzer/latest/APIReference/API_CheckAccessNotGranted.html) API operation.
- To check whether a resource policy can grant public access to a specified resource type, use the [CheckNoPublicAccess](https://docs.aws.amazon.com/access-analyzer/latest/APIReference/API_CheckNoPublicAccess.html) API operation.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/security-iam-awsmanpol.html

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

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-custom-policy-checks.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-custom-policy-checks.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/security-iam-awsmanpol.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed. The policy is the AWS managed policy `IAMAccessAnalyzerReadOnlyAccess`, which lists `access-analyzer:CheckAccessNotGranted` and `access-analyzer:CheckNoNewAccess`, two of the actions behind the custom policy checks described here; it is shown only as an example of the permissions involved.
- Caution: the borrowed policy uses `"Resource": "*"`, as in the AWS managed policy text; when you write a similar policy of your own, scope `Resource` down where the actions allow it. The policy does not list `access-analyzer:CheckNoPublicAccess`, which the CLI and API lists above also cover.
- A charge applies to each check for new access, as the source states; see the source for the pricing page.

## Related

- [README](./README.md)
- [Validate policies with IAM Access Analyzer](./access-analyzer-policy-validation.md)
- [Checks for validating policies](./access-analyzer-checks-validating-policies.md)
- [IAM policy validation check reference (part 1 of 4)](./access-analyzer-reference-policy-checks-1.md)
