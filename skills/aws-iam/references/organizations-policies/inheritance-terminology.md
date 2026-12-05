---
source: https://docs.aws.amazon.com/organizations/latest/userguide/inheritance-terminology.html
---

# Inheritance terminology

## Signature / Usage

This topic uses the following terms when discussing declarative policy inheritance.

**Policy inheritance**  
The interaction of policies at differing levels of an organization, moving from the top-level root of the organization, down through the organizational unit (OU) hierarchy to individual accounts.  
You can attach policies to the organization root, OUs, individual accounts, and to any combination of these organization entities. Policy inheritance refers to declarative policies that are attached to the organization root or to an OU. All accounts that are members of the organization root or OU where a declarative policy is attached *inherit* that policy.  
For example, when declarative policies are attached to the organization root, all accounts in the organization inherit that policy. That's because all accounts in an organization are always under the organization root. When you attach a policy to a specific OU, accounts that are directly under that OU or any child OU inherit that policy. Because you can attach policies to multiple levels in the organization, accounts might inherit multiple policy documents for a single policy type.

**Parent policies**  
Policies that are attached higher in the organizational tree than policies that are attached to entities lower in the tree.  
For example, if you attach declarative policy A to the organization root, it's just a policy. If you also attach policy B to an OU under that root, policy A is the parent policy of Policy B. Policy B is the child policy of Policy A. Policy A and policy B merge to create the effective tag policy for accounts in the OU.

**Child policies**  
Policies that are attached at a lower level in the organization tree than the parent policy.

**Effective policies**  
The final, single policy document that specifies the rules that apply to an account. The effective policy is the aggregation of any policies the account inherits, plus any policy that is directly attached to the account. For more information, see [Viewing effective declarative policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_effective.html).

**Inheritance operators**  
Operators that control how inherited policies merge into a single effective policy. These operators are considered an advanced feature. Experienced policy authors can use them to limit what changes a child policy can make and how settings in policies merge. For more information, see [Inheritance operators](https://docs.aws.amazon.com/organizations/latest/userguide/policy-operators.html).

Snippet taken from https://docs.aws.amazon.com/organizations/latest/userguide/inheritance-examples.html

```
{
    "tags": {
        "costcenter": {
            "tag_key": {
                "@@assign": "CostCenter"
            },
            "tag_value": {
                "@@assign": [
                    "Development",
                    "Support"
                ]
            }
        }
    }
}
```

### Understanding declarative policy inheritance

> [!IMPORTANT]
> The information in this section does ***not*** apply to authorization policies: service control policies (SCPs) and resource control policies (RCPs). For more information about how SCPs and RCPs work in an AWS Organizations hierarchy, see [SCP evaluation](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_evaluation.html) and [RCP evaluation](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps_evaluation.html).

You can attach declarative policies to organization entities (organization root, organizational unit (OU), or account) in your organization:
- When you attach a declarative policy to the organization root, all OUs and accounts in the organization inherit that policy.
- When you attach a declarative policy to a specific OU, accounts that are directly under that OU or any child OU inherit the policy.
- When you attach a declarative policy to a specific account, it affects only that account.

Because you can attach declarative policies to multiple levels in the organization, accounts can inherit multiple policies.

This following topics explain how parent policies and child policies are processed into the effective policy for an account.

## Notes

- Source: https://docs.aws.amazon.com/organizations/latest/userguide/inheritance-terminology.html (Markdown twin https://docs.aws.amazon.com/organizations/latest/userguide/inheritance-terminology.md; retrieved 2026-12-02; guide Document history latest entry 2026-09-25)
- Source: https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_inheritance_mgmt.html (Markdown twin https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_inheritance_mgmt.md; retrieved 2026-12-02; guide Document history latest entry 2026-09-25): merged as "Understanding declarative policy inheritance" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/organizations/latest/userguide/inheritance-examples.html (retrieved 2026-12-02): borrowed because the page defines terms used in declarative policy inheritance and this snippet is a policy used in the inheritance examples; the source page has no code.

## Related

- [README](./README.md)
- [Inheritance operators](./policy-operators.md)
- [Inheritance examples](./inheritance-examples.md)
- [Viewing effective declarative policies](./orgs-manage-policies-effective.md)
