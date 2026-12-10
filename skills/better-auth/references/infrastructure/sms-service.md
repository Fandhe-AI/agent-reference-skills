# SMS Service

Managed SMS for OTP codes (phone verification, two-factor, sign-in OTP), via `sendSMS` / `createSMSSender` from `@better-auth/infra`.

## Signature / Usage

```ts
import { sendSMS } from "@better-auth/infra";

const result = await sendSMS({
  to: "+1234567890",
  code: "123456",
  template: "phone-verification",
});

if (!result.success) {
  console.error("Failed to send SMS:", result.error);
}
```

These helpers return a result instead of throwing when delivery fails. Reusable sender:

```ts
import { createSMSSender } from "@better-auth/infra";

const smsSender = createSMSSender({
  apiKey: process.env.BETTER_AUTH_API_KEY,
});

await smsSender.send({
  to: "+1234567890",
  code: "123456",
  template: "two-factor",
});
```

```ts
async function sendSMS(
  options: SendSMSOptions,
  config?: SMSConfig
): Promise<SendSMSResult>

const smsSender = createSMSSender(config?: SMSConfig);
await smsSender.send(options);

interface SendSMSResult {
  success: boolean;
  messageId?: string;
  error?: string;
}
```

Use with Better Auth (`dash()` does not send SMS for you; pass `sendSMS` into the plugin callback that already receives the OTP, such as `phoneNumber.sendOTP`, keep it `async`, and `await` the send):

Adapted (not in the official docs): added `advanced.backgroundTasks.handler` (`waitUntil` from your platform) so the awaited send runs off the response path and the response time does not reveal whether the phone number exists.

```ts
import { betterAuth } from "better-auth";
import { phoneNumber } from "better-auth/plugins";
import { sendSMS } from "@better-auth/infra";

export const auth = betterAuth({
  advanced: {
    backgroundTasks: { handler: waitUntil },
  },
  plugins: [
    phoneNumber({
      sendOTP: async ({ phoneNumber, code }) => {
        const result = await sendSMS({
          to: phoneNumber,
          code,
          template: "phone-verification",
        });
        if (!result.success) {
          console.error("Failed to send SMS:", result.error);
        }
      },
    }),
  ],
});
```

## Options / Props

`SendSMSOptions`:

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| to | string | Yes | Phone number in E.164 format |
| code | string | Yes | The OTP code to send |
| template | SMSTemplateId | No | `phone-verification`, `two-factor`, or `sign-in-otp`. Omit for a generic verification message |
| clientIp | string | No | End-user IP for abuse limits. Omit in Better Auth callbacks. If you send outside a request, pass only an IP your server determined, never a client-supplied value |

Templates:

| Template | Example message |
| --- | --- |
| phone-verification | Your verification code is 123456. It expires in 10 minutes. |
| two-factor | Your two-factor authentication code is 123456. Do not share this code with anyone. |
| sign-in-otp | Your sign-in code is 123456. It expires in 10 minutes. |
| (none) | Your verification code is 123456. |

`SMSConfig` (second argument to `sendSMS`, or the argument to `createSMSSender`):

| Option | Type | Description |
| --- | --- | --- |
| `apiKey` | `string` | Your API key. Falls back to `BETTER_AUTH_API_KEY`. |
| `apiUrl` | `string` | Better Auth Infrastructure API URL. Default: `https://dash.better-auth.com` |
| `apiOptions` | `object` | HTTP client options. Accepts `timeout?: number` (ms, default `3000`) and `headers?: Record<string, string>`. |
| `apiTimeout` | `number` | Deprecated alias for `apiOptions.timeout`. |

Plan requirements: Transactional SMS is not available on Starter; available on Pro, Business, Enterprise.

## Notes

- Call `sendSMS` and `createSMSSender` from server code only; they authenticate with your Infrastructure API key. SMS delivery is intended only for authentication flows. Install `@better-auth/infra` and set `BETTER_AUTH_API_KEY` as described in `getting-started.md`; if you omit `apiKey` or `apiUrl`, the client reads `BETTER_AUTH_API_KEY` and `BETTER_AUTH_API_URL`.
- Adapted: the `Use with Better Auth` sample adds `advanced.backgroundTasks.handler`, which the official sample omits (the official page only mentions it in a callout), so Better Auth passes the `sendOTP` promise to the handler and the response does not wait for delivery. `waitUntil` is your platform's function (for example from `cloudflare:workers`). Without a handler, `sendOTP` is awaited. Do not `void` the send in the callback.
- Phone numbers must be E.164 (`+[country code][number]`), e.g. `+14155551234` (UK `+447911123456`, Germany `+4915112345678`, Japan `+819012345678`). No missing `+`, spaces, dashes, or parentheses.
- On serverless, set `advanced.backgroundTasks.handler` to your platform's `waitUntil`; Better Auth then passes the `sendOTP` promise to the handler, so the HTTP response does not wait for delivery (v1.7.30 docs). The v1.7.10 docs said not to await the send (timing attack on number existence); the v1.7.30 official sample awaits it, and the earlier version of this page showed a non-awaited form, which no longer matches the official guidance.
- Treat `error` as an opaque string. The v1.7.10 docs listed the error strings `"API key not configured"` and `"Invalid phone number"`; the v1.7.30 docs no longer list error strings.
- Source: https://www.better-auth.com/docs/infrastructure/services/sms (better-auth v1.7.30 docs)

## Related

- [Email Service](./email-service.md)
- [Dashboard Plugin (dash)](./dashboard.md)
