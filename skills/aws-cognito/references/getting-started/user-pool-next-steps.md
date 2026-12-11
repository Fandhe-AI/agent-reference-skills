---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-next-steps.html
---

# Add more features and security options to your user pool

## Signature / Usage

After you have followed the tutorials to complete example applications, you can broaden the scope of your user pool implementation. Or, if you didn't create a test application, create a new user pool according to your preferences. You can customize user pool features for other applications or [add external identity providers](https://docs.aws.amazon.com/cognito/latest/developerguide/tutorial-create-user-pool-social-idp.html). As you plan your move to put Amazon Cognito user pools in production applications, you can evaluate [additional examples and tutorials](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-guided-setup.html).

If your next priority is to examine and apply application security options in your user pools, see [Security best practices for Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-security-best-practices.html).

Amazon Cognito has feature plans that add functional and security options when you opt in to higher tiers. You can start with the *Lite* plan, add advanced authentication and authorization options with the *Essentials* plan, and add automated-reasoning security guardrails with the *Plus* plan. For more information, see [User pool feature plans](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sign-in-feature-plans.html).

The following are some additional Amazon Cognito user pools features:
- [Apply branding to managed login pages](https://docs.aws.amazon.com/cognito/latest/developerguide/managed-login-branding.html)
- [Adding MFA to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-mfa.html)
- [Advanced security with threat protection](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-threat-protection.html)
- [Customizing user pool workflows with Lambda triggers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html)
- [Using Amazon Pinpoint for user pool analytics](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-pinpoint-integration.html)

For an overview of Amazon Cognito authentication and authorization models, see [How authentication works with Amazon Cognito](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-how-to-authenticate.html).

To access other AWS services after a successful user pool authentication, see [Accessing AWS services using an identity pool after sign-in](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-integrating-user-pools-with-identity-pools.html).

In addition to using the AWS Management Console and the user pool SDKs, you can also manage your user pools by using the [AWS Command Line Interface](https://docs.aws.amazon.com/cli/latest/reference/cognito-idp/index.html).

Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/tutorial-create-user-pool-social-idp.html

```
https://{{<your-user-pool-domain>}}/oauth2/idpresponse
```

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-next-steps.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-next-steps.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/tutorial-create-user-pool-social-idp.html (retrieved 2026-12-11): the source page has no code, so the identity provider response URL that the social and SAML 2.0 sign-in tutorials listed on this page configure is borrowed.
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists at the start of pages and sections are omitted; list markers `+` are written as `-`; the wording is unchanged.
- Distinction: IAM, IAM Identity Center and AWS STS are covered by the `aws-iam` skill; this page covers only the Amazon Cognito side.
- Distinction: AWS Lambda itself is covered by the `aws-lambda` skill; this page covers only how Amazon Cognito uses it.

## Related

- [README](./README.md)
- [Your first sign-in: an end-to-end walkthrough](./get-started-first-sign-in.md)
- [Create a new application in the Amazon Cognito console](./getting-started-user-pools-application.md)
- [Other application options](./getting-started-user-pools-application-other-options.md)
- [Add social sign-in to your user pool](./tutorial-create-user-pool-social-idp.md)
- [Add a SAML 2.0 identity provider](./tutorial-create-user-pool-saml-idp.md)
- [Guided setup options for Amazon Cognito](./cognito-guided-setup.md)
