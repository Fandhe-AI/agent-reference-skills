---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_waf-regional.html
---

# AWS WAF Regional IAM actions, resources and condition keys (`waf-regional`)

## Signature / Usage

Use `waf-regional:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `waf-regional` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/waf/latest/APIReference/API_waf_PutPermissionPolicy.html (lines 101-118 of its Markdown twin https://docs.aws.amazon.com/waf/latest/APIReference/API_waf_PutPermissionPolicy.md, retrieved 2026-12-24, verbatim: a resource-based policy example, not an identity-based policy, from the service's own documentation):

```json
{
   "Version": "2012-10-17",
    "Statement": [
        {
          "Effect": "Allow",
          "Principal": {
          "AWS": "arn:aws:iam::111111111111:user/MyUserName"
                       },
           "Action": [
               "waf:UpdateWebACL",
               "waf-regional:UpdateWebACL",
               "waf:GetRuleGroup",
               "waf-regional:GetRuleGroup"

                     ]
         }
                  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `waf-regional:AssociateWebACL` | Grants permission to associate a web ACL with a resource | Write | loadbalancer/app/\*, webacl\* | `aws:ResourceTag/${TagKey}` |
| `waf-regional:CreateByteMatchSet` | Grants permission to create a ByteMatchSet | Write | bytematchset\* | not listed |
| `waf-regional:CreateGeoMatchSet` | Grants permission to create a GeoMatchSet | Write | geomatchset\* | not listed |
| `waf-regional:CreateIPSet` | Grants permission to create an IPSet | Write | ipset\* | not listed |
| `waf-regional:CreateRateBasedRule` | Grants permission to create a RateBasedRule | Write | ratebasedrule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `waf-regional:CreateRegexMatchSet` | Grants permission to create a RegexMatchSet | Write | regexmatchset\* | not listed |
| `waf-regional:CreateRegexPatternSet` | Grants permission to create a RegexPatternSet | Write | regexpatternset\* | not listed |
| `waf-regional:CreateRule` | Grants permission to create a Rule | Write | rule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `waf-regional:CreateRuleGroup` | Grants permission to create a RuleGroup | Write | rulegroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `waf-regional:CreateSizeConstraintSet` | Grants permission to create a SizeConstraintSet | Write | sizeconstraintset\* | not listed |
| `waf-regional:CreateSqlInjectionMatchSet` | Grants permission to create an SqlInjectionMatchSet | Write | sqlinjectionmatchset\* | not listed |
| `waf-regional:CreateWebACL` | Grants permission to create a WebACL | Permissions management, Write | webacl\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `waf-regional:CreateWebACLMigrationStack` | Grants permission to create a CloudFormation web ACL template in an S3 bucket for the purposes of migrating the web ACL from AWS WAF Classic to AWS WAF v2 | Write | webacl\* | `aws:ResourceTag/${TagKey}` |
| `waf-regional:CreateXssMatchSet` | Grants permission to create an XssMatchSet | Write | xssmatchset\* | not listed |
| `waf-regional:DeleteByteMatchSet` | Grants permission to delete a ByteMatchSet | Write | bytematchset\* | not listed |
| `waf-regional:DeleteGeoMatchSet` | Grants permission to delete a GeoMatchSet | Write | geomatchset\* | not listed |
| `waf-regional:DeleteIPSet` | Grants permission to delete an IPSet | Write | ipset\* | not listed |
| `waf-regional:DeleteLoggingConfiguration` | Grants permission to delete a LoggingConfiguration from a web ACL | Write | webacl\* | `aws:ResourceTag/${TagKey}` |
| `waf-regional:DeletePermissionPolicy` | Grants permission to delete an IAM policy from a rule group | Permissions management, Write | rulegroup\* | `aws:ResourceTag/${TagKey}` |
| `waf-regional:DeleteRateBasedRule` | Grants permission to delete a RateBasedRule | Write | ratebasedrule\* | `aws:ResourceTag/${TagKey}` |
| `waf-regional:DeleteRegexMatchSet` | Grants permission to delete a RegexMatchSet | Write | regexmatchset\* | not listed |
| `waf-regional:DeleteRegexPatternSet` | Grants permission to delete a RegexPatternSet | Write | regexpatternset\* | not listed |
| `waf-regional:DeleteRule` | Grants permission to delete a Rule | Write | rule\* | `aws:ResourceTag/${TagKey}` |
| `waf-regional:DeleteRuleGroup` | Grants permission to delete a RuleGroup | Write | rulegroup\* | `aws:ResourceTag/${TagKey}` |
| `waf-regional:DeleteSizeConstraintSet` | Grants permission to delete a SizeConstraintSet | Write | sizeconstraintset\* | not listed |
| `waf-regional:DeleteSqlInjectionMatchSet` | Grants permission to delete an SqlInjectionMatchSet | Write | sqlinjectionmatchset\* | not listed |
| `waf-regional:DeleteWebACL` | Grants permission to delete a WebACL | Permissions management, Write | webacl\* | `aws:ResourceTag/${TagKey}` |
| `waf-regional:DeleteXssMatchSet` | Grants permission to delete an XssMatchSet | Write | xssmatchset\* | not listed |
| `waf-regional:DisassociateWebACL` | Grants permission to delete an association between a web ACL and a resource | Write | loadbalancer/app/\* | not listed |
| `waf-regional:GetByteMatchSet` | Grants permission to retrieve a ByteMatchSet | Read | bytematchset\* | not listed |
| `waf-regional:GetChangeToken` | Grants permission to retrieve a change token to use in create, update, and delete requests | Read | not listed | not listed |
| `waf-regional:GetChangeTokenStatus` | Grants permission to retrieve the status of a change token | Read | not listed | not listed |
| `waf-regional:GetGeoMatchSet` | Grants permission to retrieve a GeoMatchSet | Read | geomatchset\* | not listed |
| `waf-regional:GetIPSet` | Grants permission to retrieve an IPSet | Read | ipset\* | not listed |
| `waf-regional:GetLoggingConfiguration` | Grants permission to retrieve a LoggingConfiguration | Read | webacl\* | `aws:ResourceTag/${TagKey}` |
| `waf-regional:GetPermissionPolicy` | Grants permission to retrieve an IAM policy attached to a RuleGroup | Read | rulegroup\* | `aws:ResourceTag/${TagKey}` |
| `waf-regional:GetRateBasedRule` | Grants permission to retrieve a RateBasedRule | Read | ratebasedrule\* | `aws:ResourceTag/${TagKey}` |
| `waf-regional:GetRateBasedRuleManagedKeys` | Grants permission to retrieve the array of IP addresses that are currently being blocked by a RateBasedRule | Read | ratebasedrule\* | `aws:ResourceTag/${TagKey}` |
| `waf-regional:GetRegexMatchSet` | Grants permission to retrieve a RegexMatchSet | Read | regexmatchset\* | not listed |
| `waf-regional:GetRegexPatternSet` | Grants permission to retrieve a RegexPatternSet | Read | regexpatternset\* | not listed |
| `waf-regional:GetRule` | Grants permission to retrieve a Rule | Read | rule\* | `aws:ResourceTag/${TagKey}` |
| `waf-regional:GetRuleGroup` | Grants permission to retrieve a RuleGroup | Read | rulegroup\* | `aws:ResourceTag/${TagKey}` |
| `waf-regional:GetSampledRequests` | Grants permission to retrieve detailed information for a sample set of web requests | Read | webacl | `aws:ResourceTag/${TagKey}` |
| `waf-regional:GetSizeConstraintSet` | Grants permission to retrieve a SizeConstraintSet | Read | sizeconstraintset\* | not listed |
| `waf-regional:GetSqlInjectionMatchSet` | Grants permission to retrieve an SqlInjectionMatchSet | Read | sqlinjectionmatchset\* | not listed |
| `waf-regional:GetWebACL` | Grants permission to retrieve a WebACL | Read | webacl\* | `aws:ResourceTag/${TagKey}` |
| `waf-regional:GetWebACLForResource` | Grants permission to retrieve a WebACL that's associated with a specified resource | Read | loadbalancer/app/\* | not listed |
| `waf-regional:GetXssMatchSet` | Grants permission to retrieve an XssMatchSet | Read | xssmatchset\* | not listed |
| `waf-regional:ListActivatedRulesInRuleGroup` | Grants permission to retrieve an array of ActivatedRule objects | List | not listed | not listed |
| `waf-regional:ListByteMatchSets` | Grants permission to retrieve an array of ByteMatchSetSummary objects | List | not listed | not listed |
| `waf-regional:ListGeoMatchSets` | Grants permission to retrieve an array of GeoMatchSetSummary objects | List | not listed | not listed |
| `waf-regional:ListIPSets` | Grants permission to retrieve an array of IPSetSummary objects | List | not listed | not listed |
| `waf-regional:ListLoggingConfigurations` | Grants permission to retrieve an array of LoggingConfiguration objects | List | not listed | not listed |
| `waf-regional:ListRateBasedRules` | Grants permission to retrieve an array of RuleSummary objects | List | not listed | not listed |
| `waf-regional:ListRegexMatchSets` | Grants permission to retrieve an array of RegexMatchSetSummary objects | List | not listed | not listed |
| `waf-regional:ListRegexPatternSets` | Grants permission to retrieve an array of RegexPatternSetSummary objects | List | not listed | not listed |
| `waf-regional:ListResourcesForWebACL` | Grants permission to retrieve an array of resources associated with a specified WebACL | List | webacl\* | `aws:ResourceTag/${TagKey}` |
| `waf-regional:ListRuleGroups` | Grants permission to retrieve an array of RuleGroup objects | List | not listed | not listed |
| `waf-regional:ListRules` | Grants permission to retrieve an array of RuleSummary objects | List | not listed | not listed |
| `waf-regional:ListSizeConstraintSets` | Grants permission to retrieve an array of SizeConstraintSetSummary objects | List | not listed | not listed |
| `waf-regional:ListSqlInjectionMatchSets` | Grants permission to retrieve an array of SqlInjectionMatchSet objects | List | not listed | not listed |
| `waf-regional:ListSubscribedRuleGroups` | Grants permission to retrieve an array of RuleGroup objects that you are subscribed to | List | not listed | not listed |
| `waf-regional:ListTagsForResource` | Grants permission to lists the Tags for a resource | Read | ratebasedrule, rule, rulegroup, webacl | `aws:ResourceTag/${TagKey}` |
| `waf-regional:ListWebACLs` | Grants permission to retrieve an array of WebACLSummary objects | List | not listed | not listed |
| `waf-regional:ListXssMatchSets` | Grants permission to retrieve an array of XssMatchSet objects | List | not listed | not listed |
| `waf-regional:PutLoggingConfiguration` | Grants permission to associates a LoggingConfiguration with a web ACL | Write | webacl\* | `aws:ResourceTag/${TagKey}` |
| `waf-regional:PutPermissionPolicy` | Grants permission to attach an IAM policy to a specified rule group, to support rule group sharing between accounts | Permissions management, Write | rulegroup\* | `aws:ResourceTag/${TagKey}` |
| `waf-regional:TagResource` | Grants permission to add a Tag to a resource | Tagging, Write | ratebasedrule, rule, rulegroup, webacl | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `waf-regional:UntagResource` | Grants permission to remove a Tag from a resource | Tagging, Write | ratebasedrule, rule, rulegroup, webacl | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `waf-regional:UpdateByteMatchSet` | Grants permission to insert or delete ByteMatchTuple objects in a ByteMatchSet | Write | bytematchset\* | not listed |
| `waf-regional:UpdateGeoMatchSet` | Grants permission to insert or delete GeoMatchConstraint objects in a GeoMatchSet | Write | geomatchset\* | not listed |
| `waf-regional:UpdateIPSet` | Grants permission to insert or delete IPSetDescriptor objects in an IPSet | Write | ipset\* | not listed |
| `waf-regional:UpdateRateBasedRule` | Grants permission to insert or delete predicate objects in a rate based rule and update the RateLimit in the rule | Write | ratebasedrule\* | `aws:ResourceTag/${TagKey}` |
| `waf-regional:UpdateRegexMatchSet` | Grants permission to insert or delete RegexMatchTuple objects in a RegexMatchSet | Write | regexmatchset\* | not listed |
| `waf-regional:UpdateRegexPatternSet` | Grants permission to insert or delete RegexPatternStrings in a RegexPatternSet | Write | regexpatternset\* | not listed |
| `waf-regional:UpdateRule` | Grants permission to insert or delete predicate objects in a Rule | Write | rule\* | `aws:ResourceTag/${TagKey}` |
| `waf-regional:UpdateRuleGroup` | Grants permission to insert or delete ActivatedRule objects in a RuleGroup | Write | rulegroup\* | `aws:ResourceTag/${TagKey}` |
| `waf-regional:UpdateSizeConstraintSet` | Grants permission to insert or delete SizeConstraint objects in a SizeConstraintSet | Write | sizeconstraintset\* | not listed |
| `waf-regional:UpdateSqlInjectionMatchSet` | Grants permission to insert or delete SqlInjectionMatchTuple objects in an SqlInjectionMatchSet | Write | sqlinjectionmatchset\* | not listed |
| `waf-regional:UpdateWebACL` | Grants permission to insert or delete ActivatedRule objects in a WebACL | Permissions management, Write | webacl\* | `aws:ResourceTag/${TagKey}` |
| `waf-regional:UpdateXssMatchSet` | Grants permission to insert or delete XssMatchTuple objects in an XssMatchSet | Write | xssmatchset\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `bytematchset` | `arn:${Partition}:waf-regional:${Region}:${Account}:bytematchset/${Id}` | not listed |
| `geomatchset` | `arn:${Partition}:waf-regional:${Region}:${Account}:geomatchset/${Id}` | not listed |
| `ipset` | `arn:${Partition}:waf-regional:${Region}:${Account}:ipset/${Id}` | not listed |
| `loadbalancer/app/` | `arn:${Partition}:elasticloadbalancing:${Region}:${Account}:loadbalancer/app/${LoadBalancerName}/${LoadBalancerId}` | not listed |
| `ratebasedrule` | `arn:${Partition}:waf-regional:${Region}:${Account}:ratebasedrule/${Id}` | `aws:ResourceTag/${TagKey}` |
| `regexmatchset` | `arn:${Partition}:waf-regional:${Region}:${Account}:regexmatch/${Id}` | not listed |
| `regexpatternset` | `arn:${Partition}:waf-regional:${Region}:${Account}:regexpatternset/${Id}` | not listed |
| `rule` | `arn:${Partition}:waf-regional:${Region}:${Account}:rule/${Id}` | `aws:ResourceTag/${TagKey}` |
| `rulegroup` | `arn:${Partition}:waf-regional:${Region}:${Account}:rulegroup/${Id}` | `aws:ResourceTag/${TagKey}` |
| `sizeconstraintset` | `arn:${Partition}:waf-regional:${Region}:${Account}:sizeconstraintset/${Id}` | not listed |
| `sqlinjectionmatchset` | `arn:${Partition}:waf-regional:${Region}:${Account}:sqlinjectionset/${Id}` | not listed |
| `webacl` | `arn:${Partition}:waf-regional:${Region}:${Account}:webacl/${Id}` | `aws:ResourceTag/${TagKey}` |
| `xssmatchset` | `arn:${Partition}:waf-regional:${Region}:${Account}:xssmatchset/${Id}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters actions based on the allowed set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters actions based on tag-value assoicated with the resource | String |
| `aws:TagKeys` | Filters actions based on the presence of mandatory tags in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateWebACL` | not listed | `waf-regional:AssociateWebACL`, `apigateway:SetWebACL`, `elasticloadbalancing:SetWebAcl` |
| `CreateByteMatchSet` | not listed | `waf-regional:CreateByteMatchSet` |
| `CreateGeoMatchSet` | not listed | `waf-regional:CreateGeoMatchSet` |
| `CreateIPSet` | not listed | `waf-regional:CreateIPSet` |
| `CreateRateBasedRule` | not listed | `waf-regional:CreateRateBasedRule`, `waf-regional:TagResource` |
| `CreateRegexMatchSet` | not listed | `waf-regional:CreateRegexMatchSet` |
| `CreateRegexPatternSet` | not listed | `waf-regional:CreateRegexPatternSet` |
| `CreateRule` | not listed | `waf-regional:CreateRule`, `waf-regional:TagResource` |
| `CreateRuleGroup` | not listed | `waf-regional:CreateRuleGroup`, `waf-regional:TagResource` |
| `CreateSizeConstraintSet` | not listed | `waf-regional:CreateSizeConstraintSet` |
| `CreateSqlInjectionMatchSet` | not listed | `waf-regional:CreateSqlInjectionMatchSet` |
| `CreateWebACL` | not listed | `waf-regional:CreateWebACL`, `waf-regional:TagResource` |
| `CreateWebACLMigrationStack` | not listed | `waf-regional:CreateWebACLMigrationStack` |
| `CreateXssMatchSet` | not listed | `waf-regional:CreateXssMatchSet` |
| `DeleteByteMatchSet` | not listed | `waf-regional:DeleteByteMatchSet` |
| `DeleteGeoMatchSet` | not listed | `waf-regional:DeleteGeoMatchSet` |
| `DeleteIPSet` | not listed | `waf-regional:DeleteIPSet` |
| `DeleteLoggingConfiguration` | not listed | `waf-regional:DeleteLoggingConfiguration` |
| `DeletePermissionPolicy` | not listed | `waf-regional:DeletePermissionPolicy` |
| `DeleteRateBasedRule` | not listed | `waf-regional:DeleteRateBasedRule` |
| `DeleteRegexMatchSet` | not listed | `waf-regional:DeleteRegexMatchSet` |
| `DeleteRegexPatternSet` | not listed | `waf-regional:DeleteRegexPatternSet` |
| `DeleteRule` | not listed | `waf-regional:DeleteRule` |
| `DeleteRuleGroup` | not listed | `waf-regional:DeleteRuleGroup` |
| `DeleteSizeConstraintSet` | not listed | `waf-regional:DeleteSizeConstraintSet` |
| `DeleteSqlInjectionMatchSet` | not listed | `waf-regional:DeleteSqlInjectionMatchSet` |
| `DeleteWebACL` | not listed | `waf-regional:DeleteWebACL` |
| `DeleteXssMatchSet` | not listed | `waf-regional:DeleteXssMatchSet` |
| `DisassociateWebACL` | not listed | `apigateway:SetWebACL`, `elasticloadbalancing:SetWebAcl` |
| `GetByteMatchSet` | not listed | `waf-regional:GetByteMatchSet` |
| `GetChangeToken` | not listed | `waf-regional:GetChangeToken` |
| `GetChangeTokenStatus` | not listed | `waf-regional:GetChangeTokenStatus` |
| `GetGeoMatchSet` | not listed | `waf-regional:GetGeoMatchSet` |
| `GetIPSet` | not listed | `waf-regional:GetIPSet` |
| `GetLoggingConfiguration` | not listed | `waf-regional:GetLoggingConfiguration` |
| `GetPermissionPolicy` | not listed | `waf-regional:GetPermissionPolicy` |
| `GetRateBasedRule` | not listed | `waf-regional:GetRateBasedRule` |
| `GetRateBasedRuleManagedKeys` | not listed | `waf-regional:GetRateBasedRuleManagedKeys` |
| `GetRegexMatchSet` | not listed | `waf-regional:GetRegexMatchSet` |
| `GetRegexPatternSet` | not listed | `waf-regional:GetRegexPatternSet` |
| `GetRule` | not listed | `waf-regional:GetRule` |
| `GetRuleGroup` | not listed | `waf-regional:GetRuleGroup` |
| `GetSampledRequests` | not listed | `waf-regional:GetSampledRequests` |
| `GetSizeConstraintSet` | not listed | `waf-regional:GetSizeConstraintSet` |
| `GetSqlInjectionMatchSet` | not listed | `waf-regional:GetSqlInjectionMatchSet` |
| `GetWebACL` | not listed | `waf-regional:GetWebACL` |
| `GetWebACLForResource` | not listed | `waf-regional:GetWebACLForResource` |
| `GetXssMatchSet` | not listed | `waf-regional:GetXssMatchSet` |
| `ListActivatedRulesInRuleGroup` | not listed | `waf-regional:ListActivatedRulesInRuleGroup` |
| `ListByteMatchSets` | not listed | `waf-regional:ListByteMatchSets` |
| `ListGeoMatchSets` | not listed | `waf-regional:ListGeoMatchSets` |
| `ListIPSets` | not listed | `waf-regional:ListIPSets` |
| `ListLoggingConfigurations` | not listed | `waf-regional:ListLoggingConfigurations` |
| `ListRateBasedRules` | not listed | `waf-regional:ListRateBasedRules` |
| `ListRegexMatchSets` | not listed | `waf-regional:ListRegexMatchSets` |
| `ListRegexPatternSets` | not listed | `waf-regional:ListRegexPatternSets` |
| `ListResourcesForWebACL` | not listed | `waf-regional:ListResourcesForWebACL` |
| `ListRuleGroups` | not listed | `waf-regional:ListRuleGroups` |
| `ListRules` | not listed | `waf-regional:ListRules` |
| `ListSizeConstraintSets` | not listed | `waf-regional:ListSizeConstraintSets` |
| `ListSqlInjectionMatchSets` | not listed | `waf-regional:ListSqlInjectionMatchSets` |
| `ListSubscribedRuleGroups` | not listed | `waf-regional:ListSubscribedRuleGroups` |
| `ListTagsForResource` | not listed | `waf-regional:ListTagsForResource` |
| `ListWebACLs` | not listed | `waf-regional:ListWebACLs` |
| `ListXssMatchSets` | not listed | `waf-regional:ListXssMatchSets` |
| `PutLoggingConfiguration` | not listed | `waf-regional:PutLoggingConfiguration` |
| `PutPermissionPolicy` | not listed | `waf-regional:PutPermissionPolicy` |
| `TagResource` | not listed | `waf-regional:TagResource` |
| `UntagResource` | not listed | `waf-regional:UntagResource` |
| `UpdateByteMatchSet` | not listed | `waf-regional:UpdateByteMatchSet` |
| `UpdateGeoMatchSet` | not listed | `waf-regional:UpdateGeoMatchSet` |
| `UpdateIPSet` | not listed | `waf-regional:UpdateIPSet` |
| `UpdateRateBasedRule` | not listed | `waf-regional:UpdateRateBasedRule` |
| `UpdateRegexMatchSet` | not listed | `waf-regional:UpdateRegexMatchSet` |
| `UpdateRegexPatternSet` | not listed | `waf-regional:UpdateRegexPatternSet` |
| `UpdateRule` | not listed | `waf-regional:UpdateRule` |
| `UpdateRuleGroup` | not listed | `waf-regional:UpdateRuleGroup` |
| `UpdateSizeConstraintSet` | not listed | `waf-regional:UpdateSizeConstraintSet` |
| `UpdateSqlInjectionMatchSet` | not listed | `waf-regional:UpdateSqlInjectionMatchSet` |
| `UpdateWebACL` | not listed | `waf-regional:UpdateWebACL` |
| `UpdateXssMatchSet` | not listed | `waf-regional:UpdateXssMatchSet` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_waf-regional.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/waf/latest/APIReference/API_waf_PutPermissionPolicy.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/waf/latest/APIReference/API_waf_PutPermissionPolicy.md). The policy example in Signature / Usage (a resource-based policy example, not an identity-based policy) is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
