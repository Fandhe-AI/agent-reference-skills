---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-waf.html
---

# Associate an AWS WAF web ACL with a user pool

## Signature / Usage

AWS WAF is a web application firewall. With an AWS WAF web access control list (web ACL), you can protect your user pool from unwanted requests to your classic hosted UI, managed login, and Amazon Cognito API service endpoints. A web ACL gives you fine-grained control over all of the HTTPS web requests that your user pool responds to. For more information about AWS WAF web ACLs, see [Managing and using a web access control list (web ACL)](https://docs.aws.amazon.com/waf/latest/developerguide/web-acl.html) in the *AWS WAF Developer Guide*.

When you have an AWS WAF web ACL associated with a user pool, Amazon Cognito forwards selected non-confidential headers and contents of requests from your users to AWS WAF. AWS WAF inspects the contents of the request, compares it to the rules that you specified in your web ACL, and returns a response to Amazon Cognito. The request components that Amazon Cognito forwards to AWS WAF depend on the type of request. For managed login and the classic hosted UI, Amazon Cognito doesn't forward the request body. For more information, see [Things to know about AWS WAF web ACLs and Amazon Cognito](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-waf.html#user-pool-waf-things-to-know).

### Things to know about AWS WAF web ACLs and Amazon Cognito
- You can't configure web ACL rules to match on personally identifiable information (PII) in user pool requests, for example usernames, passwords, phone numbers, or email addresses. This data won't be available to AWS WAF. Instead, configure your web ACL rules to match on session data in the headers, path, and body like IP addresses, browser agents, and requested API operations.
- Amazon Cognito supports body-based web ACL rules only for requests to the user pools API. For managed login and the classic hosted UI, Amazon Cognito doesn't forward the request body and inspects only the headers and other non-body components.
- Web ACL rules can return your custom block response only when the browser loads a managed login page. Requests that the page sends without reloading, such as when a user submits the sign-in form, receive a default `403` block response instead.
- Requests blocked by AWS WAF do not count towards the request rate quota for any request type. The AWS WAF handler is called before the API-level throttling handlers.
- When you create a web ACL, a small amount of time passes before the web ACL has fully propagated and is available to Amazon Cognito. The propagation time can be from a few seconds to a number of minutes. AWS WAF returns a [`WAFUnavailableEntityException`](https://docs.aws.amazon.com/waf/latest/APIReference/API_AssociateWebACL.html#API_AssociateWebACL_Errors) when you attempt to associate a web ACL before it has fully propagated.
- You can associate one web ACL with each user pool.
- Your request might result in a payload that is larger than the limits of what AWS WAF can inspect. See [Oversize request component handling](https://docs.aws.amazon.com/waf/latest/developerguide/waf-rule-statement-oversize-handling.html) in the *AWS WAF Developer Guide* to learn how to configure how AWS WAF handles oversize requests from Amazon Cognito.
- You can’t associate a web ACL that uses AWS WAF [Fraud Control account takeover prevention (ATP)](https://docs.aws.amazon.com/waf/latest/developerguide/waf-atp.html) with an Amazon Cognito user pool. The ATP feature is in the `AWS-AWSManagedRulesATPRuleSet` managed rule group. Before you associate a web ACL with a user pool, be sure that it doesn’t use this managed rule group.
- When you have an AWS WAF web ACL associated with a user pool, and a rule in your web ACL presents a CAPTCHA, this can cause an unrecoverable error in managed login TOTP registration. To create a rule that has a CAPTCHA action and doesn't affect managed login TOTP, see [Configuring your AWS WAF web ACL for managed login TOTP MFA](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-mfa-totp.html#totp-waf).
- When a rule in your web ACL returns a custom block response, Amazon Cognito adds a Content-Security-Policy header to that response. This policy allows scripts only from the same origin as your user pool domain and from the AWS WAF CAPTCHA and challenge scripts that Amazon Cognito provides. It blocks any other inline or third-party script, including a script that your custom response body uses to redirect the user. For more information, see [Content-Security-Policy on custom block responses](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-waf.html#user-pool-waf-custom-response-csp).
- When a rule in your web ACL returns a custom block response with an HTTP status code of 500 or higher in response to a managed login or classic hosted UI request, Amazon Cognito returns a `403 (Forbidden)` status code instead. For more information, see [Status codes in custom block responses](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-waf.html#user-pool-waf-custom-response-status).

AWS WAF inspects requests to the following endpoints.

**Managed login and the classic hosted UI**  
Requests to all endpoints in the [User pool endpoints and managed login reference](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-userpools-server-contract-reference.html).

**Public API operations**  
Requests from your app to the Amazon Cognito API that don't use AWS credentials to authorize. This includes API operations like [InitiateAuth](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_InitiateAuth.html), [RespondToAuthChallenge](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_RespondToAuthChallenge.html), and [GetUser](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_GetUser.html). The API operations that are in scope of AWS WAF don't require authentication with AWS credentials. They are unauthenticated, or authorized with a session string or access token. For more information, see [List of API operations grouped by authorization model](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flows-public-server-side.html#user-pool-apis-auth-unauth).

You can configure the rules in your web ACL with rule actions that **Count**, **Allow**, **Block**, or present a **CAPTCHA** in response to a request that matches a rule. For more information, see [AWS WAF rules](https://docs.aws.amazon.com/waf/latest/developerguide/waf-rules.html) in the *AWS WAF Developer Guide*. Depending on the rule action, you can customize the response that Amazon Cognito returns to your users.

> [!IMPORTANT]
> Your options to customize the error response depend on the way you make an API request.
> You can customize the error code and response body of managed login requests. Amazon Cognito returns custom error codes of 500 and higher as `403`. For more information, see [Status codes in custom block responses](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-waf.html#user-pool-waf-custom-response-status). You can only present a CAPTCHA for your user to solve in managed login.
> For requests that you make with the Amazon Cognito[user pools API](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/Welcome.html), you can customize the response body of a request that receives a **Block** response. You can also specify a custom error code in the range 400–499.
> The AWS Command Line Interface (AWS CLI) and the AWS SDKs return a `ForbiddenException` error to requests that produce a **Block** or **CAPTCHA** response.

### Content-Security-Policy on custom block responses

If your custom block response relies on scripts, this policy can affect how it behaves. When a web ACL rule returns a custom block response to managed login or the classic hosted UI, Amazon Cognito adds a Content-Security-Policy (CSP) header to that response. CSP is a browser security mechanism that restricts which scripts and other resources a page can load. The policy restricts the response as follows:
- The response can include scripts and other resources from the same origin as your user pool domain.
- The response can include the AWS WAF CAPTCHA and challenge scripts that Amazon Cognito provides. Amazon Cognito allowlists these scripts so that AWS WAF CAPTCHA and challenge rule actions continue to work.

Any other inline script, and any script hosted on a domain other than your user pool domain, doesn't run. This includes a script that a custom response body uses to redirect the user, submit a form, or send a network request.

If your custom response needs to redirect the user, return an HTTP 3xx status code and a `Location` header instead of a script-based redirect. This pattern doesn't depend on script execution and isn't affected by the CSP.

This behavior applies in all AWS Regions where you can associate a web ACL with a user pool.

### Status codes in custom block responses

Amazon Cognito doesn't return `5xx` status codes from AWS WAF custom block responses. When a web ACL rule returns a custom block response with a status code of 500 or higher, Amazon Cognito responds with a `403 (Forbidden)` status code instead. The response still includes the headers and body from your custom response. This behavior applies as follows:
- **Managed login pages** – When the browser loads a managed login page, Amazon Cognito returns `403` with the headers and body from your custom response. Requests that the page sends without reloading, such as form submissions, receive the default `403` block response without your custom headers or body.
- **Classic hosted UI pages and other user pool endpoints** – Amazon Cognito returns `403` with the headers and body from your custom response for classic hosted UI pages. The [identity provider and relying party endpoints](https://docs.aws.amazon.com/cognito/latest/developerguide/federation-endpoints.html) behave the same way, whether your user pool uses managed login or classic hosted UI branding.
- **User pools API** – The user pools API returns your custom status code only when it's in the range 400–499, and returns `403` for other status codes.

### Associating a web ACL with your user pool

To work with a web ACL in your user pool, your AWS Identity and Access Management (IAM) principal must have the following Amazon Cognito and AWS WAF permissions. For information about AWS WAF permissions, see [AWS WAF API permissions](https://docs.aws.amazon.com/waf/latest/developerguide/waf-api-permissions-ref.html) in the *AWS WAF Developer Guide*.

#### JSON

Corrected (not in the official docs): `cognito-idp:ListResourcesForWebACL` is in its own statement with `"Resource": "*"` (see Notes).

```json
{
	"Version":"2012-10-17",
	"Statement": [
		{
			"Sid": "AllowWebACLUserPool",
			"Effect": "Allow",
			"Action": [
				"cognito-idp:GetWebACLForResource",
				"cognito-idp:AssociateWebACL"
			],
			"Resource": [
				"arn:aws:cognito-idp:*:{{123456789012}}:userpool/*"
			]
		},
		{
			"Sid": "AllowListResourcesForWebACL",
			"Effect": "Allow",
			"Action": "cognito-idp:ListResourcesForWebACL",
			"Resource": "*"
		},
		{
			"Sid": "AllowWebACLUserPoolWAFv2",
			"Effect": "Allow",
			"Action": [
				"wafv2:ListResourcesForWebACL",
				"wafv2:AssociateWebACL",
				"wafv2:DisassociateWebACL",
				"wafv2:GetWebACLForResource"
			],
			"Resource": "arn:aws:wafv2:*:{{123456789012}}:*/webacl/*/*"
		},
		{
			"Sid": "DisassociateWebACL1",
			"Effect": "Allow",
			"Action": "wafv2:DisassociateWebACL",
			"Resource": "*"
		},
		{
			"Sid": "DisassociateWebACL2",
			"Effect": "Allow",
			"Action": [
				"cognito-idp:DisassociateWebACL"
			],
			"Resource": [
				"arn:aws:cognito-idp:*:{{123456789012}}:userpool/*"
			]
		}
	]
}
```

Though you must grant IAM permissions, the listed actions are permission-only and don't correspond to any [API operation](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/Welcome.html).

**To activate AWS WAF for your user pool and associate a web ACL**

1. Sign in to the [Amazon Cognito console](https://console.aws.amazon.com/cognito/home).

1. In the navigation pane, choose **User Pools**, and choose the user pool you want to edit.

1. Choose the **AWS WAF** tab in the **Security** section.

1. Choose **Edit**.

1. Select **Use AWS WAF with your user pool**.  

1. Choose an **AWS WAF Web ACL** that you already created, or choose **Create web ACL in AWS WAF** to create one in a new AWS WAF session in the AWS Management Console.

1. Choose **Save changes**.

To programmatically associate a web ACL with your user pool in the AWS Command Line Interface or an SDK, use [AssociateWebACL](https://docs.aws.amazon.com/waf/latest/APIReference/API_AssociateWebACL.html) from the AWS WAF API. Amazon Cognito doesn't have a separate API operation that associates a web ACL.

### Testing and logging AWS WAF web ACLs

When you set a rule action to **Count** in your web ACL, AWS WAF adds the request to a count of requests that match the rule. To test a web ACL with your user pool, set rule actions to **Count** and consider the volume of requests that match each rule. For example, if a rule that you want to set to a **Block** action matches a large number of requests that you determine to be normal user traffic, you might need to reconfigure your rule. For more information, see [Testing and tuning your AWS WAF protections](https://docs.aws.amazon.com/waf/latest/developerguide/web-acl-testing.html) in the *AWS WAF Developer Guide.*

You can also configure AWS WAF to log request headers to an Amazon CloudWatch Logs log group, an Amazon Simple Storage Service (Amazon S3) bucket, or an Amazon Data Firehose. You can identify the Amazon Cognito requests that you make with the user pools API by the `x-amzn-cognito-client-id` and `x-amzn-cognito-operation-name`. Managed login requests only include the `x-amzn-cognito-client-id` header. For more information, see [Logging web ACL traffic](https://docs.aws.amazon.com/waf/latest/developerguide/logging.html) in the *AWS WAF Developer Guide*.

AWS WAF web ACLs are available in all user pool [feature plans](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html). The security features of AWS WAF complement Amazon Cognito threat protection. You can activate both features in a user pool. AWS WAF bills separately for the inspection of user pool requests. For more information, see [AWS WAF Pricing](https://aws.amazon.com/waf/pricing).

Logging AWS WAF request data is subject to additional billing by the service where you target your logs. For more information, see [Pricing for logging web ACL traffic information](https://docs.aws.amazon.com/waf/latest/developerguide/logging.html#logging-pricing) in the *AWS WAF Developer Guide*.

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-waf.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-waf.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists at the start of pages and sections are omitted; tabs are written as sub-headings; callouts are written as GitHub alerts; in-page links whose anchor is not a heading of this page are written as absolute URLs of this page; list markers `+` are written as `-`; the wording is unchanged.
- Omitted: the figures (images) of the source page are not reproduced; the sentences that refer to them are kept.
- Corrected from the official docs: in the policy example, `cognito-idp:ListResourcesForWebACL` is moved from the user pool statement into its own statement with `"Resource": "*"`. The Service Authorization Reference lists no resource type for it (https://docs.aws.amazon.com/service-authorization/latest/reference/list_cognito-idp.html, retrieved 2026-12-23), and an action with an empty resource types column must be given all resources (https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html, retrieved 2026-12-23).
- The AWS WAF Developer Guide (https://docs.aws.amazon.com/waf/latest/developerguide/security_iam_service-with-iam.html, retrieved 2026-12-23) describes `ListResourcesForWebACL` on the user pool resource type, which differs from the Service Authorization Reference; `"Resource": "*"` covers the user pool ARN as well.
- Distinction: this page describes how an AWS WAF web ACL is associated with an Amazon Cognito user pool. For IAM roles and policies and AWS STS see the `aws-iam` skill. AWS WAF itself is not covered by a separate skill.

## Related

- [README](./README.md)
- [Protecting user pools with threat protection](./managing-security.md)
- [Security best practices for Amazon Cognito user pools](./user-pool-security-best-practices.md)
