---
source: https://docs.aws.amazon.com/signin/latest/userguide/change-password-builder-id.html
---

# Change your AWS Builder ID password

## Signature / Usage

Your password must adhere to the following requirements:
- Passwords are case-sensitive.
- Passwords must be between 8 and 64 characters in length.
- Passwords must contain at least one character from each of the following four categories:
  - Lowercase letters (a-z)
  - Uppercase letters (A-Z)
  - Numbers (0-9)
  - Non-alphanumeric characters (\~\!@\#$%^&\*\_-\+=`\|\\(){}[]:;"'<>,.?/)
- The last three passwords cannot be reused.

> [!NOTE]
> Password changes are not available for AWS Builder ID accounts that use third-party logins such as Google or Apple. If you signed in using a third-party login, you manage your password through your third-party login account. To change your password for a third-party login:  
> For a Google Account, see [Change or reset your (Google) password](https://support.google.com/accounts/answer/41078).
> For an Apple Account, see [Change your Apple Account password](https://support.apple.com/en-us/101567).
> For a GitHub Account, see [Updating your GitHub access credentials](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/updating-your-github-access-credentials).
> For an Amazon Account, see [How to change Amazon password](https://www.amazon.com/gp/help/customer/display.html?nodeId=GSMEQJRPX6P5JZLS).

**To change your AWS Builder ID password**

1. Sign in to your AWS Builder ID profile at [https://profile.aws.amazon.com](https://profile.aws.amazon.com).

1. Choose **Security**.

1. On the **Security** page, choose **Change password**. This takes you to a new page.

1. On the **Re-enter your password** page, under **Password**, enter your current password. Then choose **Sign in**.

1. On the **Change your password** page, under **New password**, enter the new password that you want to use. Then under **Confirm password**, re-enter the new password that you want to use.

1. Choose **Change password**. You're redirected to your AWS Builder ID profile.

### Delete all active sessions for your AWS Builder ID

Under **Signed in devices**, you can view all the devices that you're currently signed in to. If you don't recognize a device, as a security best practice, first [change your password](https://docs.aws.amazon.com/signin/latest/userguide/change-password-aws_builder_id.html) and then sign out everywhere. You can sign out from all devices by deleting all your active sessions on the **Security** page for your AWS Builder ID.

> [!NOTE]
> AWS Builder ID supports 90 day extended sessions for Amazon Q Developer in an IDE. For each new IDE sign in, you can see two session entries. When you sign out of your IDE, you may continue to see IDE sessions listed under **Signed in devices** even though they are no longer valid. These sessions disappear once the 90 days expire.

**To delete all active sessions**

1. Sign in to your AWS Builder ID profile at [https://profile.aws.amazon.com](https://profile.aws.amazon.com).

1. Choose **Security**.

1. On the **Security** page, choose **Delete all active sessions**.

1. In the **Delete all sessions** dialog box, enter *delete all*. By deleting all your sessions, you sign out of all devices that you may have signed into using your AWS Builder ID, including different browsers. Then choose **Delete all sessions**.

> [!NOTE]
> When using a third-party login account like Google or Apple, deleting active AWS Builder ID sessions will not log you out of your third-party login account.

Snippet taken from https://docs.aws.amazon.com/signin/latest/userguide/sign-in-urls-defined.html

```
https://{{d-xxxxxxxxxx}}.awsapps.com/start
```

## Notes

- Source: https://docs.aws.amazon.com/signin/latest/userguide/change-password-builder-id.html (Markdown twin https://docs.aws.amazon.com/signin/latest/userguide/change-password-builder-id.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-10)
- Source: https://docs.aws.amazon.com/signin/latest/userguide/delete-sessions-builder-id.html (Markdown twin https://docs.aws.amazon.com/signin/latest/userguide/delete-sessions-builder-id.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-10): merged as "Delete all active sessions for your AWS Builder ID" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/signin/latest/userguide/sign-in-urls-defined.html (retrieved 2026-12-02): the allowlist domains page of this category lists awsapps.com addresses for AWS Builder ID sign-in, and the borrowed fence shows the awsapps.com URL format of the AWS access portal; the source page has no code and no Builder ID page of this skill contains code.

## Related

- [README](./README.md)
- [Sign in with AWS Builder ID](./sign-in-builder-id.md)
- [Create your AWS Builder ID](./create-builder-id.md)
- [AWS tools and services that use AWS Builder ID](./builder-id-apps.md)
- [Edit your AWS Builder ID profile](./edit-details-builder-id.md)
