---
source: https://docs.aws.amazon.com/organizations/latest/userguide/invalid-policy-alerts.html
---

# About invalid effective policy alerts

## Signature / Usage

*Invalid policy alerts* let you know about invalid effective policies and provide mechanisms (APIs) to identify accounts with invalid policies. AWS Organizations notifies you asynchronously when one of your accounts has an invalid effective policy. The notification appears as a banner in the AWS Organizations console page, and it is recorded as an AWS CloudTrail event.

### Detect invalid effective declarative policies in your organization

There are several ways in which you can view invalid effective declarative policies in your organization: from the AWS Management Console, AWS API, AWS Command Line Interface (CLI), or as an AWS CloudTrail event.

**Minimum permissions**  
 To find the information related to invalid effective policies of a declarative policy type in your organization, you must have permission to run the following actions:  
`organizations:ListAccountsWithInvalidEffectivePolicy`
`organizations:ListEffectivePolicyValidationErrors`
`organizations:ListRoots` - required only when using the Organizations console

#### AWS Management Console

**To view invalid effective declarative policies from the console**

1. Sign in to the [AWS Organizations console](https://console.aws.amazon.com/organizations/v2). You must sign in as an IAM user, assume an IAM role, or sign in as the root user ([not recommended](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html#lock-away-credentials)) in the organization’s management account.

1. On the **[AWS accounts](https://console.aws.amazon.com/organizations/v2/home/accounts)** page page, if your organization has invalid effective policies, a warning banner is displayed at the top of the page.

1. In the banner, click on **View detected issues** to view the list of all accounts in your organization that have invalid effective policies.

1. For each account in the list, select **View issues** to get more information on errors for each account shown under the **Effective policy issues** sections on this page.

#### AWS CLI & AWS SDKs

**To view the effective policy of a declarative policy type for an account**  
The following commands help you view accounts with invalid effective policies
- AWS CLI: [list-accounts-with-invalid-effective-policy](https://docs.aws.amazon.com/cli/latest/reference/organizations/list-accounts-with-invalid-effective-policy.html)
- AWS SDKs: [ListAccountsWithInvalidEffectivePolicy](https://docs.aws.amazon.com/organizations/latest/APIReference/API_ListAccountsWithInvalidEffectivePolicy.html)

**The following commands help you view effective policy errors on an account**
- AWS CLI: [list-effective-policy-validation-errors](https://docs.aws.amazon.com/cli/latest/reference/organizations/list-effective-policy-validation-errors.html)
- AWS SDKs: [ListEffectivePolicyValidationErrors](https://docs.aws.amazon.com/organizations/latest/APIReference/API_ListEffectivePolicyValidationErrors.html)

**AWS CloudTrail**

You can use AWS CloudTrail events to monitor when accounts in your organizations have invalid effective declarative policies and when the policies are fixed. For more information, see *Effective policy examples* in [Understanding AWS Organizations log file entries](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_cloudtrail-integration.html#understanding-service-name-entries).

If you receive an invalid effective policy notification, you can navigate through the AWS Organizations console or call these APIs from your management or delegated administrator account to find more details about the status of specific accounts and policies:
- `ListAccountsWithInvalidEffectivePolicy` – Returns a list of accounts in the organization that have invalid effective policies of a specified type.
- `ListEffectivePolicyValidationErrors` – Returns a list of validation errors for a specified account and declarative policy type. The validation errors contain details, including the error code, error description, and contributing policies that made the effective policy invalid.

### When an effective declarative policy might be considered invalid

Effective policies on an account can become invalid if they violate the constraints defined for the particular policy type. For example, a policy might be missing a required parameter in the final effective policy or exceed certain quotas defined for the policy type.

AWS Organizations validates effective policies before applying them to the accounts in your organization. This auditing process is especially beneficial if you have a large organization structure, and if your organization's policies are managed by more than one team.

**Examples of possible errors for effective policies**
- `ELEMENTS_TOO_MANY` – Occurs when a particular attribute in an effective policy exceeds the allowed limit, such as when more than 10 rules are given for a backup plan.
- `ELEMENTS_TOO_FEW` – Occurs when a particular attribute in an effective policy does not meet the minimum limit, such as when no region is defined for a backup plan.
- `KEY_REQUIRED` – Occurs when a required configuration is missing in the effective policy, such as when a backup plan is missing a backup rule.
- `RESOURCE_NOT_FOUND` – Occurs when a resource named in an effective policy doesn't exist or can't be used, such as when an Amazon Bedrock policy names a guardrail version that doesn't exist in a Region, or whose status is FAILED or DELETING.
- `AUTOMATED_REASONING_NOT_SUPPORTED` – Occurs when an Amazon Bedrock policy names a guardrail that includes an automated reasoning policy.
- `RESOURCE_NOT_SHARED` – Occurs when a resource named in an effective policy isn't shared with the organization, such as when a guardrail's resource-based policy doesn't grant `bedrock:ApplyGuardrail` to the organization.

> [!WARNING]
> If any account in the organization has an invalid effective policy, that account will not receive effective policy updates for the particular policy type. It continues with the last applied valid effective policy for the account, unless all the errors are fixed.

### Validations by policy type

**Backup policy**

Suppose that you create a backup policy with nine backup rules and attach it to the root of your organization. Later, you create another backup policy for the same backup plan – with two more rules – and attach it to any account in the organization. In that situation, there's an invalid effective policy on the account. It is invalid because the aggregation of the two policies defines 11 rules for the backup plan. The limit is 10 backup rules in a plan.

**Tag policy**

Tag policy effective policies are subject to the following validations:
- The effective tag policy size must not exceed 395,000 characters. Multi-byte characters (such as those in Chinese, Japanese, or Korean) consume more space and will reduce this limit accordingly. If the aggregation of all inherited and directly attached tag policies at an account level results in an effective policy larger than 395,000 characters, the effective policy is considered invalid.
- The number of unique required tag keys per resource type must not exceed 50. Suppose that you attach a tag policy with 30 required tag keys for EC2 instances to the root, and later attach another tag policy with 25 different required tag keys for EC2 instances to an OU. In that situation, there's an invalid effective policy on accounts in that OU. It is invalid because the aggregation of the two policies defines 55 unique required tag keys for a single resource type. The limit is 50 unique required tag keys per resource type. This limit is validated both on individual tag policies and on the aggregated effective policy.

**Amazon Bedrock policy**

When you create, update, or attach an Amazon Bedrock policy, AWS Organizations checks each guardrail that the policy names, in each Region where Amazon Bedrock is available. AWS Organizations runs this check before it applies the effective policy to an account. The effective policy is invalid in a Region if any of the following is true:
- The guardrail doesn't exist, or the specified guardrail version doesn't exist or can't be used because its status is FAILED or DELETING.
- The guardrail includes an automated reasoning policy, which organization-level enforcement doesn't accept.
- The guardrail isn't shared with your organization. The guardrail's resource-based policy must grant `bedrock:ApplyGuardrail` to your organization, and no statement in the policy can deny `bedrock:ApplyGuardrail` to your organization, because a deny overrides the grant. If the guardrail has cross-Region inference enabled, the resource-based policy of each guardrail profile must also grant `bedrock:ApplyGuardrail` to your organization. AWS Organizations reports one `RESOURCE_NOT_SHARED` error for each guardrail profile that isn't shared, and each error names the profile ARN. The path to each error is the guardrail identifier field in the policy, because the policy doesn't name the profiles. To fix these errors, share each named profile. You don't need to change the policy.

**Fixing an invalid effective policy**  
If the problem is in the policy, editing the policy to fix it is enough for AWS Organizations to automatically validate and then apply it.
If the problem is in the guardrail, for example, the guardrail isn't shared with your organization or the guardrail version doesn't exist, fix the guardrail, then update or reattach the Amazon Bedrock policy. AWS Organizations doesn't detect changes to the guardrail, so it validates and applies the policy again only after you update or reattach it.

Snippet taken from https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_effective.html

  ```bash
  $ aws organizations describe-effective-policy \
      --policy-type AISERVICES_OPT_OUT_POLICY \
      --target-id 123456789012
  {
      "EffectivePolicy": {
          "PolicyContent": "{\"services\":{\"comprehend\":{\"opt_out_policy\":\"optOut\"},   ....TRUNCATED FOR BREVITY....   "opt_out_policy\":\"optIn\"}}}",
          "LastUpdatedTimestamp": "2020-12-09T12:58:53.548000-08:00",
          "TargetId": "123456789012",
          "PolicyType": "AISERVICES_OPT_OUT_POLICY"
      }
  }
  ```

## Notes

- Source: https://docs.aws.amazon.com/organizations/latest/userguide/invalid-policy-alerts.html (Markdown twin https://docs.aws.amazon.com/organizations/latest/userguide/invalid-policy-alerts.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-22)
- Snippet taken from https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_effective.html (retrieved 2026-12-24): borrowed because invalid effective policy alerts concern effective declarative policies, and this snippet shows how to describe an effective policy with the AWS CLI; the source page has no code.

## Related

- [README](./README.md)
- [Viewing effective declarative policies](./orgs-manage-policies-effective.md)
