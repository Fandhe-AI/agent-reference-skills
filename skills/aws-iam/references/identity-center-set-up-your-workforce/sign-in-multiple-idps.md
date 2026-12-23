---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/sign-in-multiple-idps.html
---

# How users sign in with multiple external identity providers

## Signature / Usage

When you add a second identity provider (IdP), the sign-in experience changes. Users enter their username in the AWS access portal first, and IAM Identity Center redirects them to their IdP. Which IdP a user can sign in through depends on each IdP's authentication scope—an IdP set to Do not restrict can sign in matching users from other IdPs. For more information, see [How it works](https://docs.aws.amazon.com/singlesignon/latest/userguide/connect-multiple-idps.html#how-multiple-idps-work) in [Connect multiple external identity providers](https://docs.aws.amazon.com/singlesignon/latest/userguide/connect-multiple-idps.html) and [Configure authentication scope for an external identity provider](https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-idp-authentication-scope.html).

> [!NOTE]
> To help protect your directory from automated attempts to discover usernames, IAM Identity Center throttles sign-in requests. Users might also be asked to complete a CAPTCHA when they enter their username.

### Existing sessions

If a user already has an active AWS access portal session in the same browser and Region, IAM Identity Center skips the username page. The username page appears if the user signs in from a different browser, or opens a device code URL on another computer.

An active session with the IdP alone doesn't skip the username page. For example, a user might already be signed in to Okta. IAM Identity Center still needs the username to determine which IdP to redirect the user to.

### Sign in from the AWS CLI, SDKs, and IDE toolkits

Signing in from the AWS CLI, an AWS SDK, or an IDE toolkit works the same way as signing in from the AWS access portal.
- AWS CLI – When you run `aws sso login`, your browser opens the sign-in page. This applies to both the authorization code flow with PKCE (the default starting with AWS CLI version 2.22.0) and the device authorization flow (`--use-device-code`). If you use `--no-browser`, the AWS CLI prints a URL that you can open in any browser. With PKCE, the browser redirects to `127.0.0.1` on the computer that runs the AWS CLI. If your browser runs on a different computer, such as when you use a remote or headless host, use `--use-device-code`. For more information, see [Configuring IAM Identity Center authentication with the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-sso.html).
- AWS SDKs and IDE toolkits – Tools that sign in through IAM Identity Center with PKCE or device authorization, such as the AWS Toolkit and Amazon Q Developer, show the same sign-in page.
- Shortcut links – When a user opens a shortcut link and doesn't have an active session, IAM Identity Center opens the sign-in page. The user enters their username there before they sign in through their IdP. If the user already has an active session, the link goes straight to the destination, as long as the user is assigned the permission set for that account. For more information, see [Creating shortcut links to AWS Management Console destinations](https://docs.aws.amazon.com/singlesignon/latest/userguide/createshortcutlink.html).
- Login hints and automation – IAM Identity Center doesn't skip the sign-in page when a client passes the username in advance, such as in a login hint. This helps protect your instance against username enumeration. Users must enter their username and might need to complete a CAPTCHA. Scripts or workflows that pass a login hint and expect to go directly to the IdP won't work after you add a second IdP. Update them to let the user enter their username on the sign-in page.

Snippet taken from https://docs.aws.amazon.com/signin/latest/userguide/command-line-sign-in.html

```
$ aws sso login --profile {{my-profile}}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/sign-in-multiple-idps.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/sign-in-multiple-idps.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/signin/latest/userguide/command-line-sign-in.html (retrieved 2026-12-24): the source page has no code, so a snippet from a related page of this skill is borrowed; it is the AWS CLI sign-in command that the page describes.

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [Connect multiple external identity providers](./connect-multiple-idps.md)
- [Configure authentication scope for an external identity provider](./configure-idp-authentication-scope.md)
- [Creating shortcut links to AWS Management Console destinations](../identity-center-aws-access-portal/createshortcutlink.md)
