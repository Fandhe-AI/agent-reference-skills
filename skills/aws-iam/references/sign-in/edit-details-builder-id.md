---
source: https://docs.aws.amazon.com/signin/latest/userguide/edit-details-builder-id.html
---

# Edit your AWS Builder ID profile

## Signature / Usage

You can change your profile information at any time. You can edit the **Email address** and **Name** that you used to create an AWS Builder ID, as well as your **Nickname** and **Language**. When using third-party logins like Google or Apple, only **Name**, **Nickname**, and **Language** are editable.

Your **Name** is how you’re referred to in tools and services while interacting with others. Your **Nickname** indicates how you want to be known by AWS, friends, and other people you collaborate with closely.

> [!NOTE]
> Tools and services that use AWS Builder ID direct you to create and use your AWS Builder ID when needed.

**To edit your profile information**

1. Sign in to your AWS Builder ID profile at [https://profile.aws.amazon.com](https://profile.aws.amazon.com).

1. Choose **My details**.

1. On the **My details** page, choose the **Edit** button next to **Profile information**.

1. On the **Edit profile** page, make any desired changes to your **Name**, **Nickname**, and **Language**.

1. Choose **Save changes**. A green confirmation message appears at the top of the page to let you know that you updated your profile.

> [!NOTE]
> Changing your name and nickname with one of our other sign in partners does not update the same settings for your AWS Builder ID.

**To edit your contact information**

1. Sign in to your AWS Builder ID profile at [https://profile.aws.amazon.com](https://profile.aws.amazon.com).

1. Choose **My details**.

1. On the **My details** page, choose the **Edit** button next to **Contact information**.

1. On the **Edit contact information** page, change your **Email address**.

1. Choose **Verify email**. A dialog box appears.

1. In the **Verify email** dialog box, after you receive the code in your email, enter the code in **Verification code**. Choose **Verify**.

### Setting preferred language

You can choose the language that you prefer to use with your AWS Builder ID. You set your language once, on your AWS Builder ID profile, and it applies to the AWS applications and services that you access with your AWS Builder ID.

If you haven't chosen a language, **Language** shows a dash (-) on the **My details** page and **Not Set** on the **Edit profile** page. In this case, your experience doesn't change and pages continue to use the browser's language setting.

> [!NOTE]
> AWS applications and services that support this preferred language setting will use it to determine the language you see in their pages. Other applications and services might continue to appear in another language until they support this setting.

**To set your preferred language**

1. Sign in to your AWS Builder ID profile at [https://profile.aws.amazon.com](https://profile.aws.amazon.com).

1. In the navigation pane, choose **My details**.

1. On the **My details** page, choose the **Edit** button next to **Profile information**.

1. On the **Edit profile** page, for **Language**, select your preferred language.

1. Choose **Save changes**.

After you save your changes, your selected language appears under **Language** on the **My details** page.

### Add or change your recovery email

A recovery email is an alternate email address. Use it to regain access to your AWS Builder ID if you lose access to your primary sign-in method. A recovery email is optional, but we recommend that you add one. AWS Builder ID uses your recovery email to verify your identity during account recovery. Examples include when you reset a forgotten password, recover access after losing your MFA device, or switch your sign-in method from a third-party login. For more information, see [Recover your AWS Builder ID](https://docs.aws.amazon.com/signin/latest/userguide/recover-builder-id.html).

> [!NOTE]
> If you haven't set up a recovery email, AWS Builder ID prompts you to add one before you register an MFA device. This requirement helps make sure you can recover access to your AWS Builder ID if you lose your MFA device.

**To add or change your recovery email**

1. Sign in to your AWS Builder ID profile at [https://profile.aws.amazon.com](https://profile.aws.amazon.com).

1. Choose **Security**.

1. On the **Security** page, under **Authentication**, choose **Add or Edit recovery email**.

1. On the **Add recovery email** page, enter the email address that you want to use as your recovery email, and then choose **Continue**. AWS Builder ID sends a one-time password (OTP) to that email address.

1. On the **Verify your identity** page, enter the verification code, and then choose **Continue**. Depending on your email provider, it might take a few minutes for you to receive the email. Check your spam and junk folders for the code. If the code expires, choose **Resend code**.

After you verify your identity, your recovery email appears under **Authentication** on the **Security** page.

Snippet taken from https://docs.aws.amazon.com/signin/latest/userguide/sign-in-urls-defined.html

```
https://{{d-xxxxxxxxxx}}.awsapps.com/start
```

## Notes

- Source: https://docs.aws.amazon.com/signin/latest/userguide/edit-details-builder-id.html (Markdown twin https://docs.aws.amazon.com/signin/latest/userguide/edit-details-builder-id.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-10)
- Snippet taken from https://docs.aws.amazon.com/signin/latest/userguide/sign-in-urls-defined.html (retrieved 2026-12-02): the allowlist domains page of this category lists awsapps.com addresses for AWS Builder ID sign-in, and the borrowed fence shows the awsapps.com URL format of the AWS access portal; the source page has no code and no Builder ID page of this skill contains code.

## Related

- [README](./README.md)
- [Sign in with AWS Builder ID](./sign-in-builder-id.md)
- [Create your AWS Builder ID](./create-builder-id.md)
- [AWS tools and services that use AWS Builder ID](./builder-id-apps.md)
- [Change your AWS Builder ID password](./change-password-builder-id.md)
