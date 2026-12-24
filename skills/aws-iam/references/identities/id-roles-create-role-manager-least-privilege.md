---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_role-manager_least-privilege.html
---

# Apply least-privilege permissions to a role created automatically

## Signature / Usage

When creating a resource in a service console, role manager provides the IAM role that the resource needs. For some tasks, such as running your own code, AWS cannot determine in advance what permissions are required. As a result, a role can allow more permissions than the resource requires. After you know which permissions the resource needs, you can reduce the role's permissions to match.

Disabling role manager does not affect roles previously created by role manager. You can disable role manager without reducing any permissions, and you can reduce a role's permissions without disabling role manager.

### When to apply least-privilege permissions

Granting a role only the permissions its resource requires is a security best practice in line with the principle of least privilege. For most roles, role manager creates roles with well scoped permissions. For some roles, such as those for compute resources or cloud infrastructure management, it creates roles with broad permissions.

When you are ready to start scoping down roles created by role manager, we recommend starting with the roles associated with your most sensitive workloads and resources, such as anything handling PII or production data. To learn more, see [Prepare for least-privilege permissions](https://docs.aws.amazon.com/IAM/latest/UserGuide/getting-started-reduce-permissions.html).

### How to analyze unused access

When you disable role manager, AWS provides your account with a no-cost unused access analyzer in [IAM Access Analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/what-is-access-analyzer.html) for 120 days. The analyzer compares the actions that a role is allowed to perform with the actions that it has performed, and reports the unused permissions. The analyzer reviews the IAM roles in your account, including roles that you created yourself. For more information, see [No-cost unused access analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_role-manager_least-privilege.html#id_roles_create_role-manager_least-privilege_no-cost).

The **Findings** column on the **Roles** page in the IAM console shows unused permissions and unused roles from one unused access analyzer in your account. This analyzer can be the no-cost analyzer or another unused access analyzer, such as one that you create. The **Roles** page uses only unused access analyzers for your account, not for your organization. For each role, the column can show the following values:
- **Analyzing** – AWS created the no-cost analyzer today (UTC), and its first analysis might not be complete.
- **Unused permissions** – The role has permissions that it hasn't used during the analyzer's tracking period. Choose it to see the analyzer, the tracking period, and the last analyzed date. From there, you can reduce the role's permissions.
- **Unused role** – The role hasn't been used during the analyzer's tracking period. Choose it to see the analyzer, the tracking period, and the last analyzed date.
- A dash (**-**) – The analyzer has no unused permissions or unused role finding for the role. An analyzer that you just created can show a dash until it completes its first analysis.
- Blank – No unused access analyzer is available, for example after AWS removes the no-cost analyzer from an account that has no other analyzer.

The following image shows the **Findings** column with **Unused permissions**, **Unused role**, and dash (**-**) values.

If your account has two or more unused access analyzers, the **Roles** page shows a **Findings from** list next to the search field. By default, the **Findings** column shows findings from an analyzer that keeps running after AWS removes the no-cost analyzer, such as one that you create. To see a different analyzer's findings, for **Findings from**, choose that analyzer. In the list, each analyzer shows its tracking period, and the no-cost analyzer shows "Provided by AWS until" and its end date.

The following image shows the **Findings from** list. An analyzer that your account created shows **Created by this account**. The no-cost analyzer shows **Provided by AWS until** and the date that its no-cost period ends. Each analyzer shows its tracking period.

The IAM Access Analyzer console also shows findings from analyzers that you create. To review and act on findings there, see [IAM Access Analyzer findings](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-findings.html).

> [!NOTE]
> If you created your account using the new AWS experience, you must activate advanced features before you can disable role manager. For more information, see [Activate advanced AWS features](https://docs.aws.amazon.com/accounts/latest/reference/activate-advanced-features.html).

### No-cost unused access analyzer

When you disable role manager, AWS provides your account with a no-cost unused access analyzer in IAM Access Analyzer for 120 days. The analyzer reports permissions that your roles haven't used in the last 30 days. It doesn't change any roles or permissions.

The following list describes the no-cost analyzer:
- **Where to see findings:** After the analyzer's first analysis, its findings appear in the **Findings** column on the **Roles** page in the IAM console. If your account has another unused access analyzer, the **Roles** page shows that analyzer's findings by default. To see the no-cost analyzer's findings, for **Findings from**, choose the analyzer that shows "Provided by AWS until" and its end date.
- **How long it lasts:** The no-cost period is 120 days, starting on the Coordinated Universal Time (UTC) date when AWS creates the analyzer. During the no-cost period, the **Account settings** page in the IAM console shows the end date and the number of days left.
- **What happens at the end:** After the no-cost period ends, AWS removes the no-cost analyzer and its findings. The removal doesn't change your roles, permissions, or charges. If your account has no other unused access analyzer, the **Findings** column on the **Roles** page then stops showing unused permissions.
- **What it costs:** AWS doesn't charge for the no-cost analyzer. Unused access analyzers that you create are charged at standard [IAM Access Analyzer pricing](https://aws.amazon.com/iam/access-analyzer/pricing/).
- **What to do:** Use the findings to reduce your roles' permissions. For steps, see [To reduce a role's permissions in the console](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_role-manager_least-privilege.html#id_roles_create_role-manager_least-privilege_console). If your account has no other unused access analyzer and you want to keep getting findings, create one before the end date. For steps, see [Create an IAM Access Analyzer unused access analyzer](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-create-unused.html).

The following rules apply to the no-cost period:
- **Once per account:** AWS provides the no-cost analyzer once per account, even if your account already has an unused access analyzer. If you disable role manager again, during or after the no-cost period, AWS doesn't provide a second analyzer or restart the no-cost period. For accounts that disabled role manager before December 10, 2026, see the note at the end of this section.
- **The period doesn't pause:** The no-cost period continues if you enable role manager again, and the no-cost analyzer keeps running until AWS removes it.
- **Dates are in UTC:** AWS counts the no-cost period in UTC dates. For example, if AWS creates the analyzer on December 10, 2026, the no-cost period ends on April 9, 2027. The **Account settings** page shows dates with "(UTC)". Depending on your time zone, a UTC date can start on the previous day or end on the next day in your local time.
- **Warning before the end:** Starting 14 days before the end date, an alert on the **Account settings** page says that AWS will remove the no-cost analyzer and its findings. If your account has no other unused access analyzer, the alert includes a **Create analyzer** button, which opens IAM Access Analyzer. In that case, the **Roles** page also shows a notice with that button while role manager is disabled. If your account has another unused access analyzer, the alert has no button. Instead, it names the analyzer whose findings the **Roles** page shows by default after the removal.
- **After the removal:** If your account has another unused access analyzer, the **Findings** column shows that analyzer's findings by default.

> [!NOTE]
> If your account had a no-cost analyzer on December 10, 2026, its no-cost period is now 120 days instead of 90, counted from the date that AWS created the analyzer. The **Account settings** page shows the new end date.
> If your account disabled role manager before December 10, 2026, and hasn't received a no-cost analyzer, AWS doesn't create one automatically. To get one, enable role manager and then disable it. While role manager is enabled, it can create roles when you set up a supported service in the console.

### Prerequisites

To review IAM Access Analyzer findings, you need permission to perform the `access-analyzer:ListFindings` action. To apply a recommendation, you need permission to perform `iam:CreatePolicy`, `iam:AttachRolePolicy`, and `iam:DetachRolePolicy` on the role.

### To reduce a role's permissions in the console

These steps use the findings in the **Findings** column on the **Roles** page. To review and apply recommendations in the IAM Access Analyzer console instead, see [IAM Access Analyzer findings](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-findings.html).

1. Sign in to the AWS Management Console and open the IAM console.

1. In the navigation pane, choose **Roles**.

1. (Optional) If your account has two or more unused access analyzers, for **Findings from**, choose the analyzer whose findings you want to use.

1. In the **Findings** column, choose **Unused permissions** for the role whose permissions you want to reduce.

1. Review the **Analyzer**, **Tracking period**, and **Last analyzed** values, and then choose **Reduce permissions**. The popover shows the **Analyzer**, **Tracking period**, and **Last analyzed** values and the **Reduce permissions** button.

1. On the **Reduce role permissions** page, review the unused permissions reported for the role.

1. Compare the recommended permissions with the role's current permissions, and review the actions that the recommendation removes.

1. Choose **Make changes**.

### How recommended permissions work

Based on the unused access analyzer findings, IAM creates one or more customer-managed policies that contain the recommended permissions. IAM attaches the new policies before it detaches the old ones, so the role keeps its permissions throughout the change.

For example, consider an AWS Lambda execution role. IAM Access Analyzer reports which of the role's permissions are unused and recommends a policy scoped to the actions that the role performed, such as writing logs to Amazon CloudWatch Logs. You review the recommendation against what the function does, confirm that it covers everything the function needs, and apply it. The role then allows only the actions the function needs.

> [!IMPORTANT]
> The recommendation is based on activity during the analyzer's tracking period, which is the last 30 days for the no-cost analyzer. A permission that the resource uses infrequently on a longer time horizon, such as for a quarterly job, can appear as unused. Review the recommendation against what your workload needs before you apply it.
> After you change a role's policies or trust policies, role manager no longer manages that role. The role will not pick up any version changes to the role template that was originally used to create the role.

IAM limits the number of managed policies that you can attach to a role. If applying the recommendation would exceed that limit, the console notifies you and does not apply the change. For information about this quota, see [IAM and AWS STS quotas](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_iam-quotas.html).

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_role-manager.html

```
aws iam get-account-properties
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_role-manager_least-privilege.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_role-manager_least-privilege.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_role-manager.html (retrieved 2026-12-24): the source page has no code, so a snippet from a related page of this skill is borrowed; it is the AWS CLI command that shows whether role manager is enabled.
- Omitted: the images (screenshots and diagrams) of the source page; sentences that point to an image (for example "the following diagram" or "the following image") refer to a figure that is not reproduced here.

## Related

- [identities](./README.md)
