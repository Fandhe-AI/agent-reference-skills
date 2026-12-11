---
source: https://docs.aws.amazon.com/signin/latest/userguide/sign-in-urls-defined.html
---

# Determine your sign-in URL

## Signature / Usage

> [!NOTE]
> Our new AWS experience lets you build using AWS accounts created with preconfigured defaults. If you have regulated workloads, want complete control over where your content is stored, or require advanced features right away, such as networking and security services, [sign up for AWS (advanced)](https://docs.aws.amazon.com/accounts/latest/reference/getting-started.html). [Compare sign-up options](https://docs.aws.amazon.com/accounts/latest/reference/sign-up-for-aws.html#compare-sign-up-options).

Use one of the following URLs to access AWS depending on what kind of AWS user you are. For more information, see [Determine your user type](https://docs.aws.amazon.com/signin/latest/userguide/user-types-list.html).

### AWS account sign-in URL

If you need to access a project and sign in with a method you already have, like Google or GitHub, use the AWS account sign-in URL. You also need to use the AWS account sign-in URL if you want root user or IAM user access.

The URL is the following: [`https://console.aws.amazon.com/`](https://console.aws.amazon.com/)

### AWS Settings

AWS Settings is available if you sign in using our new AWS experience. AWS Settings lets you access all projects you own, and projects shared with you. You can also use AWS Settings to modify your billing settings and invite team members.

The URL is the following: `settings.aws.com`

### AWS access portal

The AWS access portal is a specific sign-in URL for users in IAM Identity Center to sign in and access your account. When an administrator creates the user in IAM Identity Center the administrator chooses whether the user receives either an email invitation to join IAM Identity Center or a message from the administrator or help desk employee that contains a one-time password and AWS access portal URL. The format of specific sign-in URL is like the following examples:

```
https://{{d-xxxxxxxxxx}}.awsapps.com/start
```

or

```
https://{{your_subdomain}}.awsapps.com/start
```

The specific sign-in URL varies because your administrator can customize it. The specific sign-in URL might begin with the letter D followed by 10 randomized numbers and letters. Your subdomain might also be used in the sign-in URL and may include your company name like the following example:

> [!NOTE]
> We recommend that you bookmark the specific sign-in URL for your AWS access portal so that you can access it later.

For more information about your AWS access portal, see [Using the AWS access portal](https://docs.aws.amazon.com/singlesignon/latest/userguide/using-the-portal.html).

### IAM user sign-in URL

IAM users can access the AWS Management Console with a specific IAM user sign-in URL. The IAM user sign-in URL combines your AWS account ID or alias and `signin.aws.amazon.com/console`

An example of what an IAM user sign-in URL looks like:

```
https://{{account_alias_or_id}}.signin.aws.amazon.com/console/
```

If your account ID is 111122223333, your sign-in URL would be:

If you're experiencing issues accessing your AWS account with your IAM user sign-in URL, see [Resilience in AWS Identity and Access Management](https://docs.aws.amazon.com/IAM/latest/UserGuide/disaster-recovery-resiliency.html) for more information.

### Federated identity URL

The sign-in URL for a federated identity varies. The external identity or external Identity Provider (IdP) determines the sign-in URL for federated identities. The external identity could be Windows Active Directory, Login with Amazon, Facebook, or Google. Contact your administrator for more details on how to sign in as a federated identity.

For more information about federated identities, see [About web identity federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_oidc.html).

### AWS Builder ID URL

The URL for your AWS Builder ID profile is [https://profile.aws.amazon.com/](https://profile.aws.amazon.com/). When using your AWS Builder ID, the sign-in URL depends on what service you want to access. For example, to sign in to Amazon CodeCatalyst, go to [https://codecatalyst.aws/login](https://codecatalyst.aws/login).

## Notes

- Source: https://docs.aws.amazon.com/signin/latest/userguide/sign-in-urls-defined.html (Markdown twin https://docs.aws.amazon.com/signin/latest/userguide/sign-in-urls-defined.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-10)
- Figures referenced by the source page are not reproduced.
- Mechanical change: links that the Markdown twin wraps whole in a code span (a backtick before the opening bracket and after the closing parenthesis, so the link is not rendered) are written as links whose text is code-formatted, as on the rendered page; the text is unchanged.

## Related

- [README](./README.md)
- [Determine your user type](./user-types-list.md)
- [Domains to add to your allow list](./allowlist-domains.md)
