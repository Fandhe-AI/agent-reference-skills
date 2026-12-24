---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_wafv2.html
---

# AWS WAF V2 IAM actions, resources and condition keys (`wafv2`)

## Signature / Usage

Use `wafv2:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `wafv2` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/waf/latest/developerguide/security_iam_id-based-policy-examples.html (lines 308-322 of its Markdown twin https://docs.aws.amazon.com/waf/latest/developerguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
   "Version":"2012-10-17",
   "Statement": [
      {
         "Effect": "Allow",
         "Action": [
            "wafv2:*"
         ],
         "Resource": [
        "arn:aws:wafv2:us-east-1:444455556666:regional/webacl/test123/112233d7c-86b2-458b-af83-51c51example",
        "arn:aws:wafv2:us-east-1:444455556666:regional/rulegroup/test123rulegroup/555555555-6666-1234-abcd-00d11example"
         ]
      }
   ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `wafv2:AssociateWebACL` | Grants permission to associate a WebACL with a resource | Write | agentcore-gateway, amplify-app, amplifygen3-app, apigateway, apprunner, appsync, elb-proxy, loadbalancer/app/, userpool, verified-access-instance, webacl\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:CheckCapacity` | Grants permission to calculate web ACL capacity unit (WCU) requirements for a specified scope and set of rules | Read | not listed | not listed |
| `wafv2:CreateAPIKey` | Grants permission to create an API key for use in the integration of the CAPTCHA API in your JavaScript client applications | Write | not listed | not listed |
| `wafv2:CreateIPSet` | Grants permission to create an IPSet | Write | ipset\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `wafv2:CreateRegexPatternSet` | Grants permission to create a RegexPatternSet | Write | regexpatternset\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `wafv2:CreateRuleGroup` | Grants permission to create a RuleGroup | Write | ipset, regexpatternset, rulegroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `wafv2:CreateWebACL` | Grants permission to create a WebACL | Write | ipset, managedruleset, regexpatternset, rulegroup, webacl\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `wafv2:DeleteAPIKey` | Grants permission to delete an API key | Write | not listed | not listed |
| `wafv2:DeleteFirewallManagerRuleGroups` | Grants permission to delete FirewallManagedRulesGroups from a WebACL if not managed by Firewall Manager anymore | Write | webacl\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:DeleteIPSet` | Grants permission to delete an IPSet | Write | ipset\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:DeleteLoggingConfiguration` | Grants permission to delete the LoggingConfiguration from a WebACL | Write | webacl\* | `aws:ResourceTag/${TagKey}`, `wafv2:LogScope` |
| `wafv2:DeletePermissionPolicy` | Grants permission to delete the PermissionPolicy on a RuleGroup | Permissions management, Write | rulegroup\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:DeleteRegexPatternSet` | Grants permission to delete a RegexPatternSet | Write | regexpatternset\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:DeleteRuleGroup` | Grants permission to delete a RuleGroup | Write | rulegroup\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:DeleteWebACL` | Grants permission to delete a WebACL | Write | webacl\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:DescribeAllManagedProducts` | Grants permission to retrieve product information for a managed rule group | Read | not listed | not listed |
| `wafv2:DescribeManagedProductsByVendor` | Grants permission to retrieve product information for a managed rule group by a given vendor | Read | not listed | not listed |
| `wafv2:DescribeManagedRuleGroup` | Grants permission to retrieve high-level information for a managed rule group | Read | not listed | not listed |
| `wafv2:DisassociateWebACL` | Grants permission to disassociate a WebACL from an application resource | Write | agentcore-gateway, amplify-app, amplifygen3-app, apigateway, apprunner, appsync, elb-proxy, loadbalancer/app/, userpool, verified-access-instance | not listed |
| `wafv2:GenerateMobileSdkReleaseUrl` | Grants permission to generate a presigned download URL for the specified release of the mobile SDK | Read | not listed | not listed |
| `wafv2:GetDecryptedAPIKey` | Grants permission to return your API key in decrypted form. Use this to check the token domains that you have defined for the key | Read | not listed | not listed |
| `wafv2:GetEvent` | Grants permission to retrieve the full details of a single event detected for a WebACL, including its summary, event actors, tracking timeline | Read | webacl\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:GetEventActor` | Grants permission to retrieve the full details of a single event actor, including its latest observed attributes, associated events, and attribute history | Read | not listed | not listed |
| `wafv2:GetIPSet` | Grants permission to retrieve details about an IPSet | Read | ipset\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:GetLoggingConfiguration` | Grants permission to retrieve LoggingConfiguration for a WebACL | Read | webacl\* | `aws:ResourceTag/${TagKey}`, `wafv2:LogScope` |
| `wafv2:GetManagedRuleSet` | Grants permission to retrieve details about a ManagedRuleSet | Read | managedruleset\* | not listed |
| `wafv2:GetMobileSdkRelease` | Grants permission to retrieve information for the specified mobile SDK release, including release notes and tags | Read | not listed | not listed |
| `wafv2:GetPermissionPolicy` | Grants permission to retrieve a PermissionPolicy for a RuleGroup | Read | rulegroup\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:GetRateBasedStatementManagedKeys` | Grants permission to retrieve the keys that are currently blocked by a rate-based rule | Read | webacl\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:GetRegexPatternSet` | Grants permission to retrieve details about a RegexPatternSet | Read | regexpatternset\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:GetRevenueStatistics` | Grants permission to retrieve monetization revenue statistics ranked by source or path within a specified time window | Read | not listed | not listed |
| `wafv2:GetRevenueStatisticsSummary` | Grants permission to retrieve a summary of monetization revenue statistics within a specified time window | Read | not listed | not listed |
| `wafv2:GetRevenueStatisticsTimeSeries` | Grants permission to retrieve monetization revenue statistics as a time series within a specified time window | Read | not listed | not listed |
| `wafv2:GetRuleGroup` | Grants permission to retrieve details about a RuleGroup | Read | rulegroup\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:GetSampledRequests` | Grants permission to retrieve detailed information about a sampling of web requests | Read | webacl\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:GetTopPathStatisticsByTraffic` | Grants permission to retrieve aggregated path statistics with bot traffic analysis for a WebACL within a specified time window | Read | webacl\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:GetWebACL` | Grants permission to retrieve details about a WebACL | Read | webacl\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:GetWebACLForResource` | Grants permission to retrieve the WebACL that's associated with a resource | Read | agentcore-gateway, amplify-app, amplifygen3-app, apigateway, apprunner, appsync, elb-proxy, loadbalancer/app/, userpool, verified-access-instance, webacl\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:ListAPIKeys` | Grants permission to retrieve a list of the API keys that you've defined for the specified scope | List | not listed | not listed |
| `wafv2:ListAvailableManagedRuleGroupVersions` | Grants permission to retrieve an array of managed rule group versions that are available for you to use | List | not listed | not listed |
| `wafv2:ListAvailableManagedRuleGroups` | Grants permission to retrieve an array of managed rule groups that are available for you to use | List | not listed | not listed |
| `wafv2:ListEventActors` | Grants permission to retrieve a list of event actor summaries for your account | List | not listed | not listed |
| `wafv2:ListEvents` | Grants permission to retrieve a list of event summaries for the web ACLs in your account | List | not listed | not listed |
| `wafv2:ListEventsByWebACL` | Grants permission to retrieve a list of event summaries for a specific WebACL | List | webacl\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:ListIPSets` | Grants permission to retrieve an array of IPSetSummary objects for the IP sets that you manage | List | not listed | not listed |
| `wafv2:ListLoggingConfigurations` | Grants permission to retrieve an array of your LoggingConfiguration objects | List | not listed | `wafv2:LogScope` |
| `wafv2:ListManagedRuleSets` | Grants permission to retrieve an array of your ManagedRuleSet objects | List | not listed | not listed |
| `wafv2:ListMobileSdkReleases` | Grants permission to retrieve a list of the available releases for the mobile SDK and the specified device platform | List | not listed | not listed |
| `wafv2:ListRegexPatternSets` | Grants permission to retrieve an array of RegexPatternSetSummary objects for the regex pattern sets that you manage | List | not listed | not listed |
| `wafv2:ListResourcesForWebACL` | Grants permission to retrieve an array of the Amazon Resource Names (ARNs) for the resources that are associated with a web ACL | List | agentcore-gateway, amplify-app, amplifygen3-app, apprunner, elb-proxy, userpool, verified-access-instance, webacl\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:ListRuleGroups` | Grants permission to retrieve an array of RuleGroupSummary objects for the rule groups that you manage | List | not listed | not listed |
| `wafv2:ListSettlementRecords` | Grants permission to retrieve a list of monetization settlement records within a specified time window | List | not listed | not listed |
| `wafv2:ListTagsForResource` | Grants permission to list tags for a resource | Read | ipset, regexpatternset, rulegroup, webacl | `aws:ResourceTag/${TagKey}` |
| `wafv2:ListWebACLs` | Grants permission to retrieve an array of WebACLSummary objects for the web ACLs that you manage | List | not listed | not listed |
| `wafv2:PutLoggingConfiguration` | Grants permission to enable a LoggingConfiguration, to start logging for a web ACL | Write | webacl\* | `aws:ResourceTag/${TagKey}`, `wafv2:LogDestinationResource`, `wafv2:LogScope` |
| `wafv2:PutManagedRuleSetVersions` | Grants permission to enable create a new or update an existing version of a ManagedRuleSet | Write | managedruleset\*, rulegroup\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:PutPermissionPolicy` | Grants permission to attach an IAM policy to a resource, used to share rule groups between accounts | Permissions management, Write | rulegroup\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:TagResource` | Grants permission to associate tags with a AWS resource | Tagging, Write | ipset, regexpatternset, rulegroup, webacl | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `wafv2:UntagResource` | Grants permission to disassociate tags from an AWS resource | Tagging, Write | ipset, regexpatternset, rulegroup, webacl | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `wafv2:UpdateIPSet` | Grants permission to update an IPSet | Write | ipset\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:UpdateManagedRuleSetVersionExpiryDate` | Grants permission to update the expiry date of a version in ManagedRuleSet | Write | managedruleset\* | not listed |
| `wafv2:UpdateRegexPatternSet` | Grants permission to update a RegexPatternSet | Write | regexpatternset\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:UpdateRuleGroup` | Grants permission to update a RuleGroup | Write | ipset, regexpatternset, rulegroup\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:UpdateWebACL` | Grants permission to update a WebACL | Write | ipset, managedruleset, regexpatternset, rulegroup, webacl\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:DescribeTopContributorsByEvent` | Grants permission to retrieve the top contributors of an event detected by the AWS WAF anti-DDoS managed rule group, used by shield:DescribeAttack | Read | not listed | not listed |
| `wafv2:DisassociateFirewallManager` | Grants permission to disassociate Firewall Manager from a WebACL | Write | webacl\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:PutFirewallManagerRuleGroups` | Grants permission to create FirewallManagedRulesGroups in a WebACL | Write | webacl\* | `aws:ResourceTag/${TagKey}` |
| `wafv2:ValidateNetworkSecurityManagerRuleConfiguration` | Grants permission to AWS Network Security Manager to validate a Rule configuration | Read | not listed | not listed |
| `wafv2:ValidateNetworkSecurityManagerWebACLConfiguration` | Grants permission to AWS Network Security Manager to validate a WebACL configuration | Read | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `agentcore-gateway` | `arn:${Partition}:bedrock-agentcore:${Region}:${Account}:gateway/${GatewayId}` | not listed |
| `amplify-app` | `arn:${Partition}:amplify:${Region}:${Account}:apps/${AppId}` | not listed |
| `amplifygen3-app` | `arn:${Partition}:amplifygen3:${Region}:${Account}:app/${AppName}` | not listed |
| `apigateway` | `arn:${Partition}:apigateway:${Region}::/restapis/${ApiId}/stages/${StageName}` | not listed |
| `apprunner` | `arn:${Partition}:apprunner:${Region}:${Account}:service/${ServiceName}/${ServiceId}` | not listed |
| `appsync` | `arn:${Partition}:appsync:${Region}:${Account}:apis/${GraphQLAPIId}` | not listed |
| `elb-proxy` | `arn:${Partition}:elasticloadbalancing:${Region}:${Account}:proxy/${ProxyName}:${ProxyId}` | not listed |
| `ipset` | `arn:${Partition}:wafv2:${Region}:${Account}:${Scope}/ipset/${Name}/${Id}` | `aws:ResourceTag/${TagKey}` |
| `loadbalancer/app/` | `arn:${Partition}:elasticloadbalancing:${Region}:${Account}:loadbalancer/app/${LoadBalancerName}/${LoadBalancerId}` | not listed |
| `managedruleset` | `arn:${Partition}:wafv2:${Region}:${Account}:${Scope}/managedruleset/${Name}/${Id}` | not listed |
| `regexpatternset` | `arn:${Partition}:wafv2:${Region}:${Account}:${Scope}/regexpatternset/${Name}/${Id}` | `aws:ResourceTag/${TagKey}` |
| `rulegroup` | `arn:${Partition}:wafv2:${Region}:${Account}:${Scope}/rulegroup/${Name}/${Id}` | `aws:ResourceTag/${TagKey}` |
| `userpool` | `arn:${Partition}:cognito-idp:${Region}:${Account}:userpool/${UserPoolId}` | not listed |
| `verified-access-instance` | `arn:${Partition}:ec2:${Region}:${Account}:verified-access-instance/${VerifiedAccessInstanceId}` | not listed |
| `webacl` | `arn:${Partition}:wafv2:${Region}:${Account}:${Scope}/webacl/${Name}/${Id}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the allowed set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag-value associated with the resource | String |
| `aws:TagKeys` | Filters access by the presence of mandatory tags in the request | ArrayOfString |
| `wafv2:LogDestinationResource` | Filters access by log destination ARN for PutLoggingConfiguration API | ARN |
| `wafv2:LogScope` | Filters access by log scope for Logging Configuration API | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateWebACL` | not listed | `wafv2:AssociateWebACL`, `apigateway:SetWebACL`, `appsync:AssociateWebACL`, `appsync:SetWebACL`, `elasticloadbalancing:CreateWebACLAssociation`, `elasticloadbalancing:SetWebAcl` |
| `CheckCapacity` | not listed | `wafv2:CheckCapacity` |
| `CreateAPIKey` | not listed | `wafv2:CreateAPIKey` |
| `CreateIPSet` | not listed | `wafv2:CreateIPSet`, `wafv2:TagResource` |
| `CreateRegexPatternSet` | not listed | `wafv2:CreateRegexPatternSet`, `wafv2:TagResource` |
| `CreateRuleGroup` | not listed | `wafv2:CreateRuleGroup`, `wafv2:TagResource` |
| `CreateWebACL` | not listed | `wafv2:CreateWebACL`, `wafv2:TagResource`, `iam:PassRole` |
| `DeleteAPIKey` | not listed | `wafv2:DeleteAPIKey` |
| `DeleteFirewallManagerRuleGroups` | not listed | `wafv2:DeleteFirewallManagerRuleGroups` |
| `DeleteIPSet` | not listed | `wafv2:DeleteIPSet` |
| `DeleteLoggingConfiguration` | not listed | `wafv2:DeleteLoggingConfiguration` |
| `DeletePermissionPolicy` | not listed | `wafv2:DeletePermissionPolicy` |
| `DeleteRegexPatternSet` | not listed | `wafv2:DeleteRegexPatternSet` |
| `DeleteRuleGroup` | not listed | `wafv2:DeleteRuleGroup` |
| `DeleteWebACL` | not listed | `wafv2:DeleteWebACL` |
| `DescribeAllManagedProducts` | not listed | `wafv2:DescribeAllManagedProducts` |
| `DescribeManagedProductsByVendor` | not listed | `wafv2:DescribeManagedProductsByVendor` |
| `DescribeManagedRuleGroup` | not listed | `wafv2:DescribeManagedRuleGroup` |
| `DisassociateWebACL` | not listed | `wafv2:DisassociateWebACL`, `apigateway:SetWebACL`, `appsync:DisassociateWebACL`, `appsync:SetWebACL`, `elasticloadbalancing:DeleteWebACLAssociation`, `elasticloadbalancing:SetWebAcl` |
| `GenerateMobileSdkReleaseUrl` | not listed | `wafv2:GenerateMobileSdkReleaseUrl` |
| `GetDecryptedAPIKey` | not listed | `wafv2:GetDecryptedAPIKey` |
| `GetEvent` | not listed | `wafv2:GetEvent` |
| `GetEventActor` | not listed | `wafv2:GetEventActor` |
| `GetIPSet` | not listed | `wafv2:GetIPSet` |
| `GetLoggingConfiguration` | not listed | `wafv2:GetLoggingConfiguration` |
| `GetManagedRuleSet` | not listed | `wafv2:GetManagedRuleSet` |
| `GetMobileSdkRelease` | not listed | `wafv2:GetMobileSdkRelease` |
| `GetPermissionPolicy` | not listed | `wafv2:GetPermissionPolicy` |
| `GetRateBasedStatementManagedKeys` | not listed | `wafv2:GetRateBasedStatementManagedKeys` |
| `GetRegexPatternSet` | not listed | `wafv2:GetRegexPatternSet` |
| `GetRevenueStatistics` | not listed | `wafv2:GetRevenueStatistics` |
| `GetRevenueStatisticsSummary` | not listed | `wafv2:GetRevenueStatisticsSummary` |
| `GetRevenueStatisticsTimeSeries` | not listed | `wafv2:GetRevenueStatisticsTimeSeries` |
| `GetRuleGroup` | not listed | `wafv2:GetRuleGroup` |
| `GetSampledRequests` | not listed | `wafv2:GetSampledRequests` |
| `GetTopPathStatisticsByTraffic` | not listed | `wafv2:GetTopPathStatisticsByTraffic` |
| `GetWebACL` | not listed | `wafv2:GetWebACL` |
| `GetWebACLForResource` | not listed | `wafv2:GetWebACLForResource`, `appsync:GetWebACLForResource`, `elasticloadbalancing:GetLoadBalancerWebACL` |
| `ListAPIKeys` | not listed | `wafv2:ListAPIKeys` |
| `ListAvailableManagedRuleGroupVersions` | not listed | `wafv2:ListAvailableManagedRuleGroupVersions` |
| `ListAvailableManagedRuleGroups` | not listed | `wafv2:ListAvailableManagedRuleGroups` |
| `ListEventActors` | not listed | `wafv2:ListEventActors` |
| `ListEvents` | not listed | `wafv2:ListEvents` |
| `ListEventsByWebACL` | not listed | `wafv2:ListEventsByWebACL` |
| `ListIPSets` | not listed | `wafv2:ListIPSets` |
| `ListLoggingConfigurations` | not listed | `wafv2:ListLoggingConfigurations` |
| `ListManagedRuleSets` | not listed | `wafv2:ListManagedRuleSets` |
| `ListMobileSdkReleases` | not listed | `wafv2:ListMobileSdkReleases` |
| `ListRegexPatternSets` | not listed | `wafv2:ListRegexPatternSets` |
| `ListResourcesForWebACL` | not listed | `wafv2:ListResourcesForWebACL`, `appsync:ListResourcesForWebACL`, `elasticloadbalancing:DescribeWebACLAssociation` |
| `ListRuleGroups` | not listed | `wafv2:ListRuleGroups` |
| `ListSettlementRecords` | not listed | `wafv2:ListSettlementRecords` |
| `ListTagsForResource` | not listed | `wafv2:ListTagsForResource` |
| `ListWebACLs` | not listed | `wafv2:ListWebACLs` |
| `PutLoggingConfiguration` | not listed | `wafv2:PutLoggingConfiguration` |
| `PutManagedRuleSetVersions` | not listed | `wafv2:PutManagedRuleSetVersions` |
| `PutPermissionPolicy` | not listed | `wafv2:PutPermissionPolicy` |
| `TagResource` | not listed | `wafv2:TagResource` |
| `UntagResource` | not listed | `wafv2:UntagResource` |
| `UpdateIPSet` | not listed | `wafv2:UpdateIPSet` |
| `UpdateManagedRuleSetVersionExpiryDate` | not listed | `wafv2:UpdateManagedRuleSetVersionExpiryDate` |
| `UpdateRegexPatternSet` | not listed | `wafv2:UpdateRegexPatternSet` |
| `UpdateRuleGroup` | not listed | `wafv2:UpdateRuleGroup` |
| `UpdateWebACL` | not listed | `wafv2:UpdateWebACL`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_wafv2.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/waf/latest/developerguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/waf/latest/developerguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
