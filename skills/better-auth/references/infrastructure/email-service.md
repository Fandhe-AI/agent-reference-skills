# Email Service

Managed transactional email with pre-built templates, via `sendEmail` / `createEmailSender` from `@better-auth/infra`.

## Signature / Usage

```ts
import { sendEmail } from "@better-auth/infra";

const result = await sendEmail({
  template: "verify-email",
  to: "user@example.com",
  variables: {
    verificationUrl: "https://yourapp.com/verify?token=abc123",
    userEmail: "user@example.com",
    userName: "John",
    appName: "Your App",
  },
});

if (!result.success) {
  console.error("Failed to send email:", result.error);
}
```

These helpers return a result instead of throwing when delivery fails. Reusable sender:

```ts
import { createEmailSender } from "@better-auth/infra";

const emailSender = createEmailSender({
  apiKey: process.env.BETTER_AUTH_API_KEY,
});

await emailSender.send({
  template: "reset-password",
  to: "user@example.com",
  variables: {
    resetLink: "https://yourapp.com/reset?token=xyz",
    userEmail: "user@example.com",
  },
});
```

Bulk send:

```ts
import { sendBulkEmails } from "@better-auth/infra";

const result = await sendBulkEmails({
  template: "reset-password",
  emails: [
    {
      to: "user1@example.com",
      variables: {
        resetLink: "https://yourapp.com/reset?token=one",
        userEmail: "user1@example.com",
      },
    },
    {
      to: "user2@example.com",
      variables: {
        resetLink: "https://yourapp.com/reset?token=two",
        userEmail: "user2@example.com",
      },
    },
  ],
});
```

```ts
async function sendEmail<T extends EmailTemplateId>(
  options: SendEmailOptions<T>,
  config?: EmailConfig
): Promise<SendEmailResult>

async function sendBulkEmails<T extends EmailTemplateId>(
  options: SendBulkEmailsOptions<T>,
  config?: EmailConfig
): Promise<SendBulkEmailsResult>

const emailSender = createEmailSender(config?: EmailConfig);
await emailSender.send(options);
await emailSender.sendBulk(options);
const templates = await emailSender.getTemplates();

interface SendEmailResult {
  success: boolean;
  messageId?: string;
  error?: string;
}

interface SendBulkEmailsResult {
  success: boolean;
  failures?: Record<string, { error?: string; messageId?: string }[]>;
}
```

Use with Better Auth (`dash()` does not send these emails for you; pass `sendEmail` into Better Auth's email callbacks, keep them `async`, and `await` the send):

Adapted (not in the official docs): added `advanced.backgroundTasks.handler` (`waitUntil` from your platform) so the awaited send runs off the response path and the password-reset response time does not reveal whether the email is registered.

```ts
import { betterAuth } from "better-auth";
import { sendEmail } from "@better-auth/infra";

export const auth = betterAuth({
  advanced: {
    backgroundTasks: { handler: waitUntil },
  },
  emailAndPassword: {
    enabled: true,
    async sendResetPassword({ user, url }) {
      const result = await sendEmail({
        template: "reset-password",
        to: user.email,
        variables: {
          resetLink: url,
          userEmail: user.email,
          userName: user.name,
          appName: "Your App",
        },
      });
      if (!result.success) {
        console.error("Failed to send email:", result.error);
      }
    },
  },
});
```

## Options / Props

Templates and their variables (optional variables in parentheses):

| Template | Required variables | Optional variables |
| --- | --- | --- |
| verify-email | verificationUrl, userEmail | verificationCode, userName, appName, expirationMinutes |
| reset-password | resetLink, userEmail | userName, appName, expirationMinutes |
| change-email | confirmationLink, newEmail, currentEmail | userName, appName, expirationMinutes |
| sign-in-otp | otpCode, userEmail | appName, expirationMinutes |
| verify-email-otp | otpCode, userEmail | appName, expirationMinutes |
| reset-password-otp | otpCode, userEmail | appName, expirationMinutes |
| magic-link | magicLink, userEmail | appName, expirationMinutes |
| two-factor | otpCode, userEmail | userName, appName, expirationMinutes |
| invitation | inviteLink, inviterName, inviterEmail, organizationName, role | appName, expirationDays |
| application-invite | inviteLink, inviterName, inviterEmail, inviteeEmail | appName, expirationDays |
| delete-account | deletionLink, userEmail | userName, appName, expirationMinutes |
| stale-account-user | userEmail, daysSinceLastActive, loginTime | userName, appName, loginLocation, loginDevice, loginIp |
| stale-account-admin | userEmail, userId, adminEmail, daysSinceLastActive, loginTime | userName, appName, loginLocation, loginDevice, loginIp |

`EmailConfig` (second argument to `sendEmail` / `sendBulkEmails`, or the argument to `createEmailSender`):

| Option | Type | Description |
| --- | --- | --- |
| `apiKey` | `string` | Your API key. Falls back to `BETTER_AUTH_API_KEY`. |
| `apiUrl` | `string` | Better Auth Infrastructure API URL. Default: `https://dash.better-auth.com` |
| `apiOptions` | `object` | HTTP client options. Accepts `timeout?: number` (ms, default `3000`) and `headers?: Record<string, string>`. |
| `apiTimeout` | `number` | Deprecated alias for `apiOptions.timeout`. |

`sendEmail` options:

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `template` | `EmailTemplateId` | Yes | Template to send. Variables are typed from this ID. |
| `to` | `string` | Yes | Recipient email address. |
| `variables` | `EmailTemplateVariables<T>` | Yes | Template variables. Required and optional fields depend on `template`. |
| `subject` | `string` | No | Subject override. Uses the template default when omitted. |
| `clientIp` | `string` | No | End-user IP for abuse limits. Omit in Better Auth callbacks. If you send outside a request, pass only an IP your server determined, never a client-supplied value. |

`sendBulkEmails` options:

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `template` | `EmailTemplateId` | Yes | Template used for every email. |
| `emails` | `Array<{ to: string; variables?: EmailTemplateVariables<T> }>` | Yes | Recipients. Per-recipient `variables` override shared `variables`. |
| `subject` | `string` | No | Subject override shared across all emails. |
| `variables` | `Record<string, string>` | No | Shared variables applied to every email. |
| `clientIp` | `string` | No | Same rules as `sendEmail`. |

Plan requirements: Transactional Email is not available on Starter; available on Pro, Business, Enterprise.

## Notes

- Call `sendEmail`, `sendBulkEmails`, and `createEmailSender` from server code only; they authenticate with your Infrastructure API key. Install `@better-auth/infra` and set `BETTER_AUTH_API_KEY` as described in `getting-started.md`. If you omit `apiKey` or `apiUrl`, the client reads `BETTER_AUTH_API_KEY` and `BETTER_AUTH_API_URL`.
- Adapted: the `Use with Better Auth` sample adds `advanced.backgroundTasks.handler`, which the official sample omits, to keep password-reset timing independent of whether the account exists. `waitUntil` is your platform's function (for example from `cloudflare:workers`).
- Better Auth callbacks: on serverless, set `advanced.backgroundTasks.handler` to your platform's `waitUntil`; Better Auth then passes the callback promise to the handler on password reset, sign-up verification, and invitations, so the HTTP response does not wait for delivery. `/send-verification-email` awaits `sendVerificationEmail` and does not use `backgroundTasks`, so that request waits for delivery. Do not `void` the send in these callbacks: Better Auth can only track a promise the callback returns. (v1.7.30 docs; the v1.7.10 docs warned against awaiting the send, and the earlier version of this page showed a `void` form, which no longer matches the official guidance.)
- `getTemplates()` lists templates available to your project and returns an empty array if the request fails. Treat `error` as an opaque string. Bulk `failures` is keyed by recipient address.
- The `dash()` / `sentinel()` plugin option `apiUrl` is a separate setting from the email client's `apiUrl`; both document the default `https://dash.better-auth.com`. (The v1.7.10 docs showed `BETTER_AUTH_API_URL=https://api.betterauth.com` for the email service.)
- The v1.7.30 overview lists pre-built templates for common authentication flows, type-safe template IDs and variables, and managed delivery (the v1.7.10 overview also named AWS SES, SendGrid, and Resend and deliverability optimization).
- Source: https://www.better-auth.com/docs/infrastructure/services/email (better-auth v1.7.30 docs)

## Related

- [SMS Service](./sms-service.md)
- [Getting Started](./getting-started.md)
