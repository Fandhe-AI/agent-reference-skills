---
source: https://docs.grok.com/developers/faq/accounts
---

# FAQ - accounts

API account questions: sign-up, email and sign-in methods, MFA recovery, login alerts and account deletion.

## Signature / Usage

### How do I create an account for the API?

You can create an account at [console.x.ai](https://console.x.ai/login?mode=sign-up). To link your X account automatically to
your SpaceXSI account, choose to sign up with X account.

> [!WARNING]
>
> You can create multiple accounts of different sign-in methods with the same email.
>
> When you sign-up with a sign-in method and with the same email, we will prompt you whether you
> want to create a new account, or link to the existing account. We will not be able to merge the
> content, subscriptions, etc. of different accounts.

### How do I update my SpaceXSI account email?

You can visit [SpaceXSI Accounts](https://accounts.x.ai). On the Account page, you can update your email.

### How do I add other sign-in methods?

Once you have signed-up for an account, you can add additional sign-in methods by going to [SpaceXSI Accounts](https://accounts.x.ai).

### I've forgotten my multi-factor authentication (MFA) method, can you remove it?

> [!NOTE]
>
> You can generate your recovery codes at [SpaceXSI Accounts](https://accounts.x.ai) Security page.

We can't remove or reset your MFA method unless you have recovery codes due to security considerations. If you would like to delete the account instead, follow [How do I report a bug or reach a human?](https://grok.com/help/troubleshooting/how-do-i-report-a-bug-or-reach-a-human) to contact support.

### If I already have an account for Grok, can I use the same account for API access?

Yes, the account is shared between Grok and the Grok API. You can manage the sign-in details at <https://accounts.x.ai>.

However, the billing is separate for Grok and Grok API. You can manage your billing for Grok API on [Grok Console](https://console.x.ai).
To manage billing for Grok, visit <https://grok.com> -> Settings -> Billing, or directly with Apple/Google if you made the
purchase via Apple App Store or Google Play.

### How do I manage my account?

You can visit [SpaceXSI Accounts](https://accounts.x.ai) to manage your account.

Please note the SpaceXSI account is different from the X account, and SpaceXSI cannot assist you with X account issues. Please
contact X via [X Help Center](https://help.x.com/) or Premium Support if you encounter any issues with your X account.

### I received an email of someone logging into my SpaceXSI account

SpaceXSI will send an email to you when someone logs into your SpaceXSI account. The login location is an approximation based on your IP address, which is dependent on your network setup and ISP and might not reflect exactly where the login happened.

If you think the login is not you, please [reset your password](https://accounts.x.ai/request-reset-password) and [clear your login sessions](https://accounts.x.ai/sessions). We also recommend all users to [add a multi-factor authentication method](https://accounts.x.ai/security).

### How do I delete my SpaceXSI account?

We are sorry to see you go!

You can visit [SpaceXSI Accounts](https://accounts.x.ai/account) to delete your account. You can restore your account by logging in again and confirming restoration within 30 days.

You can cancel the deletion within 30 days by logging in again to any SpaceXSI websites and following the prompt to confirm restoring the account.

For privacy requests, please go to: <https://privacy.x.ai>.

### Related command

Snippet taken from https://docs.grok.com/developers/quickstart, for using an API key after creating the account.

```bash
export XAI_API_KEY="your_api_key"
```

## Notes

- Figures on the source page are not reproduced; tracking parameters were removed from links.
- Source: https://docs.grok.com/developers/faq/accounts (retrieved 2026-12-23)

## Related

- [FAQ - general](./faq-general.md)
