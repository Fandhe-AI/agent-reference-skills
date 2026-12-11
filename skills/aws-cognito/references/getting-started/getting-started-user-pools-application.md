---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-user-pools-application.html
---

# Create a new application in the Amazon Cognito console

## Signature / Usage

User pools add authentication options to software applications. For the easiest getting-started experience, step into the Amazon Cognito console and follow the instructions there. The creation process there guides you not only through setup of user pool resources, but through setting up the initial pieces of your application.

When you're ready to begin, navigate to the [Amazon Cognito console](https://console.aws.amazon.com/cognito/v2/idp/user-pools) and select the button to create a new user pool. The setup process guides you through your configuration and programming-language options.

**Additional resources for authentication concepts**
- [Authentication with Amazon Cognito user pools](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication.html)
- [Understanding API, OIDC, and managed login pages authentication](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication-flows-public-server-side.html#user-pools-API-operations)
- [How authentication works with Amazon Cognito](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-how-to-authenticate.html)
- [Integrating Amazon Cognito authentication and authorization with web and mobile apps](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-integrate-apps.html)

**To create Amazon Cognito resources for your application**

1. Navigate to the [Amazon Cognito console](https://console.aws.amazon.com/cognito/). To assign permissions to your IAM principal so that they can create and manage Amazon Cognito resources, refer to [AWS managed policies for Amazon Cognito](https://docs.aws.amazon.com/cognito/latest/developerguide/security-iam-awsmanpol.html). The `AmazonCognitoPowerUser` policy is sufficient for the creation of user pools.

1. Select **Create user pool** from the **User pools** menu, or select **Get started for free in less than five minutes**.

1. Under **Define your application**, choose the **Application type** that best fits the application scenario that you want to create authentication and authorization services for.

1. In **Name your application**, enter a descriptive name or proceed with the default name.

1. You must make some basic choices under **Configure options** that support settings that you can't change after you create your user pool.

   1. Under **Options for sign-in identifiers**, tell us how you want to identify users when they sign in. You can prefer user-generated usernames, email addresses, or phone numbers. You can also allow a combination of multiple options. Amazon Cognito accepts the options that you configure here in the username field of [managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-managed-login.html) sign-in forms.

   1. Under **Required attributes for sign-up**, tell us what user information you want to collect when users register for a new account. In managed login pages, Amazon Cognito presents prompts for all required attributes.

      **Options for sign-in identifiers** influences your required attributes. **Username** requires email or phone attributes for each user so that they can receive a password-reset code in an email or SMS message. **Email** requires the email attribute, and **Phone number** requires the phone number attribute.

1. Under **Add a return URL**, enter a redirect path to your application for after users complete authentication. This location should be a route in your application that uses OpenID Connect (OIDC) libraries to process user-authentication outcomes. An example of a return URL for a test application is `https://localhost:3000/callback`. In the example NodeJS application in the Amazon Cognito console, this route employs [openid-client](https://www.npmjs.com/package/openid-client) to collect the access token and redeem it for user information. You'll be able to browse examples for your development platform after you create your resources.

1. Choose **Create your application**. Amazon Cognito creates a user pool and app client with default settings for your application type. You can configure additional options like [external identity providers](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-identity-federation.html) and [multi-factor authentication (MFA)](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-mfa.html#user-pool-configuring-mfa) after you create your initial resources.

1. On the **Set up your application** page, you can immediately get code examples for your application. To explore your new user pool, scroll down and select **Go to overview**.

1. To add more applications in the same user pool, navigate to the **App clients** menu and add a new app client. This repeats the process of application-focused creation, but only add a new app client to the existing user pool.

After you create a user pool and one or more app clients with this process, you can start testing authentication operations with managed login. These quick-start options are open to public self sign-up. We recommend that you create a testing environment with the console process, then move your finalized design to production. Spend time familiarizing yourself with the capabilities of Amazon Cognito. Then, to move to production workloads, craft custom configurations and deploy them with automation tools like AWS CloudFormation and the AWS Cloud Development Kit (AWS CDK).

Amazon Cognito makes some default configurations in this process that you can't reverse. For more information about user pool settings that you can't change and those options that you can choose in the console, see [Updating user pool and app client configuration](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-updating.html).

| Setting | Effect | How to change | More information | 
| --- | --- | --- | --- | 
| Client secret | Requires a client secret hash in authentication requests. | Create a new app client with a Traditional web application or Machine-to-machine application profile. | [Application-specific settings with app clients](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html) | 
| Preferred username | User pool doesn't accept the preferred\_username attribute as an alias. | Create a user pool programmatically with an AWS SDK. | [Customizing sign-in attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html#user-pool-settings-aliases) | 
| Case sensitivity | User pool usernames are case insensitive, for example JohnD is considered to be the same user as johnd. | Create a user pool programmatically with an AWS SDK. | [User pool case sensitivity](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-case-sensitivity.html) | 

Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/tutorial-create-user-pool-social-idp.html

```
https://{{mydomain.auth.us-east-1.amazoncognito.com}}/login?response_type=code&client_id={{1example23456789}}&redirect_uri={{https://www.example.com}}
```

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-user-pools-application.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-user-pools-application.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/tutorial-create-user-pool-social-idp.html (retrieved 2026-12-11): the source page has no code, so the managed login sign-in URL that the application sign-in flow opens is borrowed.
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-`; the wording is unchanged.
- Distinction: this page describes Amazon Cognito user pools as an AWS service. For a TypeScript authentication library see the `better-auth` skill, for Supabase Auth the `supabase` skill, and for Google Cloud Identity Platform the `gcp-security` skill.
- Distinction: IAM, IAM Identity Center and AWS STS are covered by the `aws-iam` skill; this page covers only the Amazon Cognito side.

## Related

- [README](./README.md)
- [Your first sign-in: an end-to-end walkthrough](./get-started-first-sign-in.md)
- [Other application options](./getting-started-user-pools-application-other-options.md)
- [Add more features and security options to your user pool](./user-pool-next-steps.md)
- [Add social sign-in to your user pool](./tutorial-create-user-pool-social-idp.md)
- [Add a SAML 2.0 identity provider](./tutorial-create-user-pool-saml-idp.md)
- [Guided setup options for Amazon Cognito](./cognito-guided-setup.md)
