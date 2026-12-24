---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_waf.html
---

# AWS WAF IAM actions, resources and condition keys (`waf`)

## Signature / Usage

Use `waf:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `waf` from the Service Authorization Reference.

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
| `waf:CreateByteMatchSet` | Grants permission to create a ByteMatchSet | Write | bytematchset\* | not listed |
| `waf:CreateGeoMatchSet` | Grants permission to create a GeoMatchSet | Write | geomatchset\* | not listed |
| `waf:CreateIPSet` | Grants permission to create an IPSet | Write | ipset\* | not listed |
| `waf:CreateRateBasedRule` | Grants permission to create a RateBasedRule for limiting the volume of requests from a single IP address | Write | ratebasedrule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `waf:CreateRegexMatchSet` | Grants permission to create a RegexMatchSet | Write | regexmatchset\* | not listed |
| `waf:CreateRegexPatternSet` | Grants permission to create a RegexPatternSet | Write | regexpatternset\* | not listed |
| `waf:CreateRule` | Grants permission to create a Rule for filtering web requests | Write | rule\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `waf:CreateRuleGroup` | Grants permission to create a RuleGroup, which is a collection of predefined rules that you can use in a WebACL | Write | rulegroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `waf:CreateSizeConstraintSet` | Grants permission to create a SizeConstraintSet | Write | sizeconstraintset\* | not listed |
| `waf:CreateSqlInjectionMatchSet` | Grants permission to create an SqlInjectionMatchSet | Write | sqlinjectionmatchset\* | not listed |
| `waf:CreateWebACL` | Grants permission to create a WebACL, which contains rules for filtering web requests | Permissions management, Write | webacl\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `waf:CreateWebACLMigrationStack` | Grants permission to create a CloudFormation web ACL template in an S3 bucket for the purposes of migrating the web ACL from AWS WAF Classic to AWS WAF v2 | Write | webacl\* | `aws:ResourceTag/${TagKey}` |
| `waf:CreateXssMatchSet` | Grants permission to create an XssMatchSet, which you use to detect requests that contain cross-site scripting attacks | Write | xssmatchset\* | not listed |
| `waf:DeleteByteMatchSet` | Grants permission to delete a ByteMatchSet | Write | bytematchset\* | not listed |
| `waf:DeleteGeoMatchSet` | Grants permission to delete a GeoMatchSet | Write | geomatchset\* | not listed |
| `waf:DeleteIPSet` | Grants permission to delete an IPSet | Write | ipset\* | not listed |
| `waf:DeleteLoggingConfiguration` | Grants permission to delete the LoggingConfiguration from a web ACL | Write | webacl\* | `aws:ResourceTag/${TagKey}` |
| `waf:DeletePermissionPolicy` | Grants permission to delete an IAM policy from a rule group | Permissions management, Write | rulegroup\* | `aws:ResourceTag/${TagKey}` |
| `waf:DeleteRateBasedRule` | Grants permission to delete a RateBasedRule | Write | ratebasedrule\* | `aws:ResourceTag/${TagKey}` |
| `waf:DeleteRegexMatchSet` | Grants permission to delete a RegexMatchSet | Write | regexmatchset\* | not listed |
| `waf:DeleteRegexPatternSet` | Grants permission to delete a RegexPatternSet | Write | regexpatternset\* | not listed |
| `waf:DeleteRule` | Grants permission to delete a Rule | Write | rule\* | `aws:ResourceTag/${TagKey}` |
| `waf:DeleteRuleGroup` | Grants permission to delete a RuleGroup | Write | rulegroup\* | `aws:ResourceTag/${TagKey}` |
| `waf:DeleteSizeConstraintSet` | Grants permission to delete a SizeConstraintSet | Write | sizeconstraintset\* | not listed |
| `waf:DeleteSqlInjectionMatchSet` | Grants permission to delete an SqlInjectionMatchSet | Write | sqlinjectionmatchset\* | not listed |
| `waf:DeleteWebACL` | Grants permission to delete a WebACL | Permissions management, Write | webacl\* | `aws:ResourceTag/${TagKey}` |
| `waf:DeleteXssMatchSet` | Grants permission to delete an XssMatchSet | Write | xssmatchset\* | not listed |
| `waf:GetByteMatchSet` | Grants permission to retrieve a ByteMatchSet | Read | bytematchset\* | not listed |
| `waf:GetChangeToken` | Grants permission to retrieve a change token to use in create, update, and delete requests | Read | not listed | not listed |
| `waf:GetChangeTokenStatus` | Grants permission to retrieve the status of a change token | Read | not listed | not listed |
| `waf:GetGeoMatchSet` | Grants permission to retrieve a GeoMatchSet | Read | geomatchset\* | not listed |
| `waf:GetIPSet` | Grants permission to retrieve an IPSet | Read | ipset\* | not listed |
| `waf:GetLoggingConfiguration` | Grants permission to retrieve a LoggingConfiguration for a web ACL | Read | webacl\* | `aws:ResourceTag/${TagKey}` |
| `waf:GetPermissionPolicy` | Grants permission to retrieve an IAM policy for a rule group | Read | rulegroup\* | `aws:ResourceTag/${TagKey}` |
| `waf:GetRateBasedRule` | Grants permission to retrieve a RateBasedRule | Read | ratebasedrule\* | `aws:ResourceTag/${TagKey}` |
| `waf:GetRateBasedRuleManagedKeys` | Grants permission to retrieve the array of IP addresses that are currently being blocked by a RateBasedRule | Read | ratebasedrule\* | `aws:ResourceTag/${TagKey}` |
| `waf:GetRegexMatchSet` | Grants permission to retrieve a RegexMatchSet | Read | regexmatchset\* | not listed |
| `waf:GetRegexPatternSet` | Grants permission to retrieve a RegexPatternSet | Read | regexpatternset\* | not listed |
| `waf:GetRule` | Grants permission to retrieve a Rule | Read | rule\* | `aws:ResourceTag/${TagKey}` |
| `waf:GetRuleGroup` | Grants permission to retrieve a RuleGroup | Read | rulegroup\* | `aws:ResourceTag/${TagKey}` |
| `waf:GetSampledRequests` | Grants permission to retrieve detailed information about a sample set of web requests | Read | webacl | `aws:ResourceTag/${TagKey}` |
| `waf:GetSizeConstraintSet` | Grants permission to retrieve a SizeConstraintSet | Read | sizeconstraintset\* | not listed |
| `waf:GetSqlInjectionMatchSet` | Grants permission to retrieve an SqlInjectionMatchSet | Read | sqlinjectionmatchset\* | not listed |
| `waf:GetWebACL` | Grants permission to retrieve a WebACL | Read | webacl\* | `aws:ResourceTag/${TagKey}` |
| `waf:GetXssMatchSet` | Grants permission to retrieve an XssMatchSet | Read | xssmatchset\* | not listed |
| `waf:ListActivatedRulesInRuleGroup` | Grants permission to retrieve an array of ActivatedRule objects | List | not listed | not listed |
| `waf:ListByteMatchSets` | Grants permission to retrieve an array of ByteMatchSetSummary objects | List | not listed | not listed |
| `waf:ListGeoMatchSets` | Grants permission to retrieve an array of GeoMatchSetSummary objects | List | not listed | not listed |
| `waf:ListIPSets` | Grants permission to retrieve an array of IPSetSummary objects | List | not listed | not listed |
| `waf:ListLoggingConfigurations` | Grants permission to retrieve an array of LoggingConfiguration objects | List | not listed | not listed |
| `waf:ListRateBasedRules` | Grants permission to retrieve an array of RuleSummary objects | List | not listed | not listed |
| `waf:ListRegexMatchSets` | Grants permission to retrieve an array of RegexMatchSetSummary objects | List | not listed | not listed |
| `waf:ListRegexPatternSets` | Grants permission to retrieve an array of RegexPatternSetSummary objects | List | not listed | not listed |
| `waf:ListRuleGroups` | Grants permission to retrieve an array of RuleGroup objects | List | not listed | not listed |
| `waf:ListRules` | Grants permission to retrieve an array of RuleSummary objects | List | not listed | not listed |
| `waf:ListSizeConstraintSets` | Grants permission to retrieve an array of SizeConstraintSetSummary objects | List | not listed | not listed |
| `waf:ListSqlInjectionMatchSets` | Grants permission to retrieve an array of SqlInjectionMatchSet objects | List | not listed | not listed |
| `waf:ListSubscribedRuleGroups` | Grants permission to retrieve an array of RuleGroup objects that you are subscribed to | List | not listed | not listed |
| `waf:ListTagsForResource` | Grants permission to retrieve the tags for a resource | Read | ratebasedrule, rule, rulegroup, webacl | `aws:ResourceTag/${TagKey}` |
| `waf:ListWebACLs` | Grants permission to retrieve an array of WebACLSummary objects | List | not listed | not listed |
| `waf:ListXssMatchSets` | Grants permission to retrieve an array of XssMatchSet objects | List | not listed | not listed |
| `waf:PutLoggingConfiguration` | Grants permission to associate a LoggingConfiguration with a specified web ACL | Write | webacl\* | `aws:ResourceTag/${TagKey}` |
| `waf:PutPermissionPolicy` | Grants permission to attach an IAM policy to a rule group, to share the rule group between accounts | Permissions management, Write | rulegroup\* | `aws:ResourceTag/${TagKey}` |
| `waf:TagResource` | Grants permission to add a Tag to a resource | Tagging, Write | ratebasedrule, rule, rulegroup, webacl | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `waf:UntagResource` | Grants permission to remove a Tag from a resource | Tagging, Write | ratebasedrule, rule, rulegroup, webacl | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `waf:UpdateByteMatchSet` | Grants permission to insert or delete ByteMatchTuple objects in a ByteMatchSet | Write | bytematchset\* | not listed |
| `waf:UpdateGeoMatchSet` | Grants permission to insert or delete GeoMatchConstraint objects in a GeoMatchSet | Write | geomatchset\* | not listed |
| `waf:UpdateIPSet` | Grants permission to insert or delete IPSetDescriptor objects in an IPSet | Write | ipset\* | not listed |
| `waf:UpdateRateBasedRule` | Grants permission to modify a rate based rule | Write | ratebasedrule\* | `aws:ResourceTag/${TagKey}` |
| `waf:UpdateRegexMatchSet` | Grants permission to insert or delete RegexMatchTuple objects in a RegexMatchSet | Write | regexmatchset\* | not listed |
| `waf:UpdateRegexPatternSet` | Grants permission to insert or delete RegexPatternStrings in a RegexPatternSet | Write | regexpatternset\* | not listed |
| `waf:UpdateRule` | Grants permission to modify a Rule | Write | rule\* | `aws:ResourceTag/${TagKey}` |
| `waf:UpdateRuleGroup` | Grants permission to insert or delete ActivatedRule objects in a RuleGroup | Write | rulegroup\* | `aws:ResourceTag/${TagKey}` |
| `waf:UpdateSizeConstraintSet` | Grants permission to insert or delete SizeConstraint objects in a SizeConstraintSet | Write | sizeconstraintset\* | not listed |
| `waf:UpdateSqlInjectionMatchSet` | Grants permission to insert or delete SqlInjectionMatchTuple objects in an SqlInjectionMatchSet | Write | sqlinjectionmatchset\* | not listed |
| `waf:UpdateWebACL` | Grants permission to insert or delete ActivatedRule objects in a WebACL | Permissions management, Write | webacl\* | `aws:ResourceTag/${TagKey}` |
| `waf:UpdateXssMatchSet` | Grants permission to insert or delete XssMatchTuple objects in an XssMatchSet | Write | xssmatchset\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `bytematchset` | `arn:${Partition}:waf::${Account}:bytematchset/${Id}` | not listed |
| `geomatchset` | `arn:${Partition}:waf::${Account}:geomatchset/${Id}` | not listed |
| `ipset` | `arn:${Partition}:waf::${Account}:ipset/${Id}` | not listed |
| `ratebasedrule` | `arn:${Partition}:waf::${Account}:ratebasedrule/${Id}` | `aws:ResourceTag/${TagKey}` |
| `regexmatchset` | `arn:${Partition}:waf::${Account}:regexmatch/${Id}` | not listed |
| `regexpatternset` | `arn:${Partition}:waf::${Account}:regexpatternset/${Id}` | not listed |
| `rule` | `arn:${Partition}:waf::${Account}:rule/${Id}` | `aws:ResourceTag/${TagKey}` |
| `rulegroup` | `arn:${Partition}:waf::${Account}:rulegroup/${Id}` | `aws:ResourceTag/${TagKey}` |
| `sizeconstraintset` | `arn:${Partition}:waf::${Account}:sizeconstraintset/${Id}` | not listed |
| `sqlinjectionmatchset` | `arn:${Partition}:waf::${Account}:sqlinjectionset/${Id}` | not listed |
| `webacl` | `arn:${Partition}:waf::${Account}:webacl/${Id}` | `aws:ResourceTag/${TagKey}` |
| `xssmatchset` | `arn:${Partition}:waf::${Account}:xssmatchset/${Id}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters actions based on the allowed set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters actions based on tag-value associated with the resource | String |
| `aws:TagKeys` | Filters actions based on the presence of mandatory tags in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateByteMatchSet` | not listed | `waf:CreateByteMatchSet` |
| `CreateGeoMatchSet` | not listed | `waf:CreateGeoMatchSet` |
| `CreateIPSet` | not listed | `waf:CreateIPSet` |
| `CreateRateBasedRule` | not listed | `waf:CreateRateBasedRule`, `waf:TagResource` |
| `CreateRegexMatchSet` | not listed | `waf:CreateRegexMatchSet` |
| `CreateRegexPatternSet` | not listed | `waf:CreateRegexPatternSet` |
| `CreateRule` | not listed | `waf:CreateRule`, `waf:TagResource` |
| `CreateRuleGroup` | not listed | `waf:CreateRuleGroup`, `waf:TagResource` |
| `CreateSizeConstraintSet` | not listed | `waf:CreateSizeConstraintSet` |
| `CreateSqlInjectionMatchSet` | not listed | `waf:CreateSqlInjectionMatchSet` |
| `CreateWebACL` | not listed | `waf:CreateWebACL`, `waf:TagResource` |
| `CreateWebACLMigrationStack` | not listed | `waf:CreateWebACLMigrationStack` |
| `CreateXssMatchSet` | not listed | `waf:CreateXssMatchSet` |
| `DeleteByteMatchSet` | not listed | `waf:DeleteByteMatchSet` |
| `DeleteGeoMatchSet` | not listed | `waf:DeleteGeoMatchSet` |
| `DeleteIPSet` | not listed | `waf:DeleteIPSet` |
| `DeleteLoggingConfiguration` | not listed | `waf:DeleteLoggingConfiguration` |
| `DeletePermissionPolicy` | not listed | `waf:DeletePermissionPolicy` |
| `DeleteRateBasedRule` | not listed | `waf:DeleteRateBasedRule` |
| `DeleteRegexMatchSet` | not listed | `waf:DeleteRegexMatchSet` |
| `DeleteRegexPatternSet` | not listed | `waf:DeleteRegexPatternSet` |
| `DeleteRule` | not listed | `waf:DeleteRule` |
| `DeleteRuleGroup` | not listed | `waf:DeleteRuleGroup` |
| `DeleteSizeConstraintSet` | not listed | `waf:DeleteSizeConstraintSet` |
| `DeleteSqlInjectionMatchSet` | not listed | `waf:DeleteSqlInjectionMatchSet` |
| `DeleteWebACL` | not listed | `waf:DeleteWebACL` |
| `DeleteXssMatchSet` | not listed | `waf:DeleteXssMatchSet` |
| `GetByteMatchSet` | not listed | `waf:GetByteMatchSet` |
| `GetChangeToken` | not listed | `waf:GetChangeToken` |
| `GetChangeTokenStatus` | not listed | `waf:GetChangeTokenStatus` |
| `GetGeoMatchSet` | not listed | `waf:GetGeoMatchSet` |
| `GetIPSet` | not listed | `waf:GetIPSet` |
| `GetLoggingConfiguration` | not listed | `waf:GetLoggingConfiguration` |
| `GetPermissionPolicy` | not listed | `waf:GetPermissionPolicy` |
| `GetRateBasedRule` | not listed | `waf:GetRateBasedRule` |
| `GetRateBasedRuleManagedKeys` | not listed | `waf:GetRateBasedRuleManagedKeys` |
| `GetRegexMatchSet` | not listed | `waf:GetRegexMatchSet` |
| `GetRegexPatternSet` | not listed | `waf:GetRegexPatternSet` |
| `GetRule` | not listed | `waf:GetRule` |
| `GetRuleGroup` | not listed | `waf:GetRuleGroup` |
| `GetSampledRequests` | not listed | `waf:GetSampledRequests` |
| `GetSizeConstraintSet` | not listed | `waf:GetSizeConstraintSet` |
| `GetSqlInjectionMatchSet` | not listed | `waf:GetSqlInjectionMatchSet` |
| `GetWebACL` | not listed | `waf:GetWebACL` |
| `GetXssMatchSet` | not listed | `waf:GetXssMatchSet` |
| `ListActivatedRulesInRuleGroup` | not listed | `waf:ListActivatedRulesInRuleGroup` |
| `ListByteMatchSets` | not listed | `waf:ListByteMatchSets` |
| `ListGeoMatchSets` | not listed | `waf:ListGeoMatchSets` |
| `ListIPSets` | not listed | `waf:ListIPSets` |
| `ListLoggingConfigurations` | not listed | `waf:ListLoggingConfigurations` |
| `ListRateBasedRules` | not listed | `waf:ListRateBasedRules` |
| `ListRegexMatchSets` | not listed | `waf:ListRegexMatchSets` |
| `ListRegexPatternSets` | not listed | `waf:ListRegexPatternSets` |
| `ListRuleGroups` | not listed | `waf:ListRuleGroups` |
| `ListRules` | not listed | `waf:ListRules` |
| `ListSizeConstraintSets` | not listed | `waf:ListSizeConstraintSets` |
| `ListSqlInjectionMatchSets` | not listed | `waf:ListSqlInjectionMatchSets` |
| `ListSubscribedRuleGroups` | not listed | `waf:ListSubscribedRuleGroups` |
| `ListTagsForResource` | not listed | `waf:ListTagsForResource` |
| `ListWebACLs` | not listed | `waf:ListWebACLs` |
| `ListXssMatchSets` | not listed | `waf:ListXssMatchSets` |
| `PutLoggingConfiguration` | not listed | `waf:PutLoggingConfiguration` |
| `PutPermissionPolicy` | not listed | `waf:PutPermissionPolicy` |
| `TagResource` | not listed | `waf:TagResource` |
| `UntagResource` | not listed | `waf:UntagResource` |
| `UpdateByteMatchSet` | not listed | `waf:UpdateByteMatchSet` |
| `UpdateGeoMatchSet` | not listed | `waf:UpdateGeoMatchSet` |
| `UpdateIPSet` | not listed | `waf:UpdateIPSet` |
| `UpdateRateBasedRule` | not listed | `waf:UpdateRateBasedRule` |
| `UpdateRegexMatchSet` | not listed | `waf:UpdateRegexMatchSet` |
| `UpdateRegexPatternSet` | not listed | `waf:UpdateRegexPatternSet` |
| `UpdateRule` | not listed | `waf:UpdateRule` |
| `UpdateRuleGroup` | not listed | `waf:UpdateRuleGroup` |
| `UpdateSizeConstraintSet` | not listed | `waf:UpdateSizeConstraintSet` |
| `UpdateSqlInjectionMatchSet` | not listed | `waf:UpdateSqlInjectionMatchSet` |
| `UpdateWebACL` | not listed | `waf:UpdateWebACL` |
| `UpdateXssMatchSet` | not listed | `waf:UpdateXssMatchSet` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_waf.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/waf/latest/APIReference/API_waf_PutPermissionPolicy.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/waf/latest/APIReference/API_waf_PutPermissionPolicy.md). The policy example in Signature / Usage (a resource-based policy example, not an identity-based policy) is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
