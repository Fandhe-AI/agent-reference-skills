# AWS WAF Regional API (waf-regional)

| Name | Description | Path |
|---|---|---|
| `AssociateWebACL` | Associates a web ACL with a resource, either an application load balancer or Amazon API Gateway stage. | [operations-1.md](operations-1.md#associatewebacl) |
| `CreateByteMatchSet` | Creates a `ByteMatchSet`. | [operations-1.md](operations-1.md#createbytematchset) |
| `CreateGeoMatchSet` | Creates an GeoMatchSet, which you use to specify which web requests you want to allow or block based on the country ... | [operations-1.md](operations-1.md#creategeomatchset) |
| `CreateIPSet` | Creates an IPSet, which you use to specify which web requests that you want to allow or block based on the IP addresses ... | [operations-1.md](operations-1.md#createipset) |
| `CreateRateBasedRule` | Creates a RateBasedRule. | [operations-1.md](operations-1.md#createratebasedrule) |
| `CreateRegexMatchSet` | Creates a RegexMatchSet. | [operations-1.md](operations-1.md#createregexmatchset) |
| `CreateRegexPatternSet` | Creates a `RegexPatternSet`. | [operations-1.md](operations-1.md#createregexpatternset) |
| `CreateRule` | Creates a `Rule`, which contains the `IPSet` objects, `ByteMatchSet` objects, and other predicates that identify the ... | [operations-1.md](operations-1.md#createrule) |
| `CreateRuleGroup` | Creates a `RuleGroup`. | [operations-1.md](operations-1.md#createrulegroup) |
| `CreateSizeConstraintSet` | Creates a `SizeConstraintSet`. | [operations-1.md](operations-1.md#createsizeconstraintset) |
| `CreateSqlInjectionMatchSet` | Creates a SqlInjectionMatchSet, which you use to allow, block, or count requests that contain snippets of SQL code in a ... | [operations-1.md](operations-1.md#createsqlinjectionmatchset) |
| `CreateWebACL` | Creates a `WebACL`, which contains the `Rules` that identify the CloudFront web requests that you want to allow, block, ... | [operations-1.md](operations-1.md#createwebacl) |
| `CreateWebACLMigrationStack` | Creates an AWS CloudFormation WAFV2 template for the specified web ACL in the specified Amazon S3 bucket. | [operations-1.md](operations-1.md#createwebaclmigrationstack) |
| `CreateXssMatchSet` | Creates an XssMatchSet, which you use to allow, block, or count requests that contain cross-site scripting attacks in ... | [operations-1.md](operations-1.md#createxssmatchset) |
| `DeleteByteMatchSet` | Permanently deletes a ByteMatchSet. | [operations-1.md](operations-1.md#deletebytematchset) |
| `DeleteGeoMatchSet` | Permanently deletes a GeoMatchSet. | [operations-1.md](operations-1.md#deletegeomatchset) |
| `DeleteIPSet` | Permanently deletes an IPSet. | [operations-1.md](operations-1.md#deleteipset) |
| `DeleteLoggingConfiguration` | Permanently deletes the LoggingConfiguration from the specified web ACL. | [operations-1.md](operations-1.md#deleteloggingconfiguration) |
| `DeletePermissionPolicy` | Permanently deletes an IAM policy from the specified RuleGroup. | [operations-1.md](operations-1.md#deletepermissionpolicy) |
| `DeleteRateBasedRule` | Permanently deletes a RateBasedRule. | [operations-1.md](operations-1.md#deleteratebasedrule) |
| `DeleteRegexMatchSet` | Permanently deletes a RegexMatchSet. | [operations-1.md](operations-1.md#deleteregexmatchset) |
| `DeleteRegexPatternSet` | Permanently deletes a RegexPatternSet. | [operations-1.md](operations-1.md#deleteregexpatternset) |
| `DeleteRule` | Permanently deletes a Rule. | [operations-1.md](operations-1.md#deleterule) |
| `DeleteRuleGroup` | Permanently deletes a RuleGroup. | [operations-1.md](operations-1.md#deleterulegroup) |
| `DeleteSizeConstraintSet` | Permanently deletes a SizeConstraintSet. | [operations-1.md](operations-1.md#deletesizeconstraintset) |
| `DeleteSqlInjectionMatchSet` | Permanently deletes a SqlInjectionMatchSet. | [operations-1.md](operations-1.md#deletesqlinjectionmatchset) |
| `DeleteWebACL` | Permanently deletes a WebACL. | [operations-1.md](operations-1.md#deletewebacl) |
| `DeleteXssMatchSet` | Permanently deletes an XssMatchSet. | [operations-1.md](operations-1.md#deletexssmatchset) |
| `DisassociateWebACL` | Removes a web ACL from the specified resource, either an application load balancer or Amazon API Gateway stage. | [operations-1.md](operations-1.md#disassociatewebacl) |
| `GetByteMatchSet` | Returns the ByteMatchSet specified by `ByteMatchSetId`. | [operations-1.md](operations-1.md#getbytematchset) |
| `GetChangeToken` | When you want to create, update, or delete AWS WAF objects, get a change token and include the change token in the ... | [operations-1.md](operations-1.md#getchangetoken) |
| `GetChangeTokenStatus` | Returns the status of a `ChangeToken` that you got by calling GetChangeToken. | [operations-1.md](operations-1.md#getchangetokenstatus) |
| `GetGeoMatchSet` | Returns the GeoMatchSet that is specified by `GeoMatchSetId`. | [operations-1.md](operations-1.md#getgeomatchset) |
| `GetIPSet` | Returns the IPSet that is specified by `IPSetId`. | [operations-1.md](operations-1.md#getipset) |
| `GetLoggingConfiguration` | Returns the LoggingConfiguration for the specified web ACL. | [operations-1.md](operations-1.md#getloggingconfiguration) |
| `GetPermissionPolicy` | Returns the IAM policy attached to the RuleGroup. | [operations-1.md](operations-1.md#getpermissionpolicy) |
| `GetRateBasedRule` | Returns the RateBasedRule that is specified by the `RuleId` that you included in the `GetRateBasedRule` request. | [operations-1.md](operations-1.md#getratebasedrule) |
| `GetRateBasedRuleManagedKeys` | Returns an array of IP addresses currently being blocked by the RateBasedRule that is specified by the `RuleId`. | [operations-1.md](operations-1.md#getratebasedrulemanagedkeys) |
| `GetRegexMatchSet` | Returns the RegexMatchSet specified by `RegexMatchSetId`. | [operations-1.md](operations-1.md#getregexmatchset) |
| `GetRegexPatternSet` | Returns the RegexPatternSet specified by `RegexPatternSetId`. | [operations-1.md](operations-1.md#getregexpatternset) |
| `GetRule` | Returns the Rule that is specified by the `RuleId` that you included in the `GetRule` request. | [operations-1.md](operations-1.md#getrule) |
| `GetRuleGroup` | Returns the RuleGroup that is specified by the `RuleGroupId` that you included in the `GetRuleGroup` request. | [operations-1.md](operations-1.md#getrulegroup) |
| `GetSampledRequests` | Gets detailed information about a specified number of requests--a sample--that AWS WAF randomly selects from among the ... | [operations-1.md](operations-1.md#getsampledrequests) |
| `GetSizeConstraintSet` | Returns the SizeConstraintSet specified by `SizeConstraintSetId`. | [operations-1.md](operations-1.md#getsizeconstraintset) |
| `GetSqlInjectionMatchSet` | Returns the SqlInjectionMatchSet that is specified by `SqlInjectionMatchSetId`. | [operations-1.md](operations-1.md#getsqlinjectionmatchset) |
| `GetWebACL` | Returns the WebACL that is specified by `WebACLId`. | [operations-1.md](operations-1.md#getwebacl) |
| `GetWebACLForResource` | Returns the web ACL for the specified resource, either an application load balancer or Amazon API Gateway stage. | [operations-1.md](operations-1.md#getwebaclforresource) |
| `GetXssMatchSet` | Returns the XssMatchSet that is specified by `XssMatchSetId`. | [operations-1.md](operations-1.md#getxssmatchset) |
| `ListActivatedRulesInRuleGroup` | Returns an array of ActivatedRule objects. | [operations-1.md](operations-1.md#listactivatedrulesinrulegroup) |
| `ListByteMatchSets` | Returns an array of ByteMatchSetSummary objects. | [operations-1.md](operations-1.md#listbytematchsets) |
| `ListGeoMatchSets` | Returns an array of GeoMatchSetSummary objects in the response. | [operations-1.md](operations-1.md#listgeomatchsets) |
| `ListIPSets` | Returns an array of IPSetSummary objects in the response. | [operations-1.md](operations-1.md#listipsets) |
| `ListLoggingConfigurations` | Returns an array of LoggingConfiguration objects. | [operations-1.md](operations-1.md#listloggingconfigurations) |
| `ListRateBasedRules` | Returns an array of RuleSummary objects. | [operations-1.md](operations-1.md#listratebasedrules) |
| `ListRegexMatchSets` | Returns an array of RegexMatchSetSummary objects. | [operations-2.md](operations-2.md#listregexmatchsets) |
| `ListRegexPatternSets` | Returns an array of RegexPatternSetSummary objects. | [operations-2.md](operations-2.md#listregexpatternsets) |
| `ListResourcesForWebACL` | Returns an array of resources associated with the specified web ACL. | [operations-2.md](operations-2.md#listresourcesforwebacl) |
| `ListRuleGroups` | Returns an array of RuleGroup objects. | [operations-2.md](operations-2.md#listrulegroups) |
| `ListRules` | Returns an array of RuleSummary objects. | [operations-2.md](operations-2.md#listrules) |
| `ListSizeConstraintSets` | Returns an array of SizeConstraintSetSummary objects. | [operations-2.md](operations-2.md#listsizeconstraintsets) |
| `ListSqlInjectionMatchSets` | Returns an array of SqlInjectionMatchSet objects. | [operations-2.md](operations-2.md#listsqlinjectionmatchsets) |
| `ListSubscribedRuleGroups` | Returns an array of RuleGroup objects that you are subscribed to. | [operations-2.md](operations-2.md#listsubscribedrulegroups) |
| `ListTagsForResource` | Retrieves the tags associated with the specified AWS resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `ListWebACLs` | Returns an array of WebACLSummary objects in the response. | [operations-2.md](operations-2.md#listwebacls) |
| `ListXssMatchSets` | Returns an array of XssMatchSet objects. | [operations-2.md](operations-2.md#listxssmatchsets) |
| `PutLoggingConfiguration` | Associates a LoggingConfiguration with a specified web ACL. | [operations-2.md](operations-2.md#putloggingconfiguration) |
| `PutPermissionPolicy` | Attaches an IAM policy to the specified resource. | [operations-2.md](operations-2.md#putpermissionpolicy) |
| `TagResource` | Associates tags with the specified AWS resource. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | For the latest version of AWS WAF, use the AWS WAFV2 API and see the AWS WAF Developer Guide. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateByteMatchSet` | Inserts or deletes ByteMatchTuple objects (filters) in a ByteMatchSet. | [operations-2.md](operations-2.md#updatebytematchset) |
| `UpdateGeoMatchSet` | Inserts or deletes GeoMatchConstraint objects in an `GeoMatchSet`. | [operations-2.md](operations-2.md#updategeomatchset) |
| `UpdateIPSet` | Inserts or deletes IPSetDescriptor objects in an `IPSet`. | [operations-2.md](operations-2.md#updateipset) |
| `UpdateRateBasedRule` | Inserts or deletes Predicate objects in a rule and updates the `RateLimit` in the rule. | [operations-2.md](operations-2.md#updateratebasedrule) |
| `UpdateRegexMatchSet` | Inserts or deletes RegexMatchTuple objects (filters) in a RegexMatchSet. | [operations-2.md](operations-2.md#updateregexmatchset) |
| `UpdateRegexPatternSet` | Inserts or deletes `RegexPatternString` objects in a RegexPatternSet. | [operations-2.md](operations-2.md#updateregexpatternset) |
| `UpdateRule` | Inserts or deletes Predicate objects in a `Rule`. | [operations-2.md](operations-2.md#updaterule) |
| `UpdateRuleGroup` | Inserts or deletes ActivatedRule objects in a `RuleGroup`. | [operations-2.md](operations-2.md#updaterulegroup) |
| `UpdateSizeConstraintSet` | Inserts or deletes SizeConstraint objects (filters) in a SizeConstraintSet. | [operations-2.md](operations-2.md#updatesizeconstraintset) |
| `UpdateSqlInjectionMatchSet` | Inserts or deletes SqlInjectionMatchTuple objects (filters) in a SqlInjectionMatchSet. | [operations-2.md](operations-2.md#updatesqlinjectionmatchset) |
| `UpdateWebACL` | Inserts or deletes ActivatedRule objects in a `WebACL`. | [operations-2.md](operations-2.md#updatewebacl) |
| `UpdateXssMatchSet` | Inserts or deletes XssMatchTuple objects (filters) in an XssMatchSet. | [operations-2.md](operations-2.md#updatexssmatchset) |
| Data types | Structures, unions, enums and errors referenced by the operations of `waf-regional`. | [shapes-1.md](shapes-1.md) |
