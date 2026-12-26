# Phone Number

The Phone Number plugin enables user authentication using phone numbers. It includes OTP verification and provides secure phone-based authentication integrated with SMS providers.

## Signature / Usage

### Setup (server side)

```typescript
import { betterAuth } from "better-auth"
import { phoneNumber } from "better-auth/plugins"

const auth = betterAuth({
    plugins: [
        phoneNumber({
            sendOTP: ({ phoneNumber, code }, ctx) => {
                // Send the OTP code via SMS
            }
        })
    ]
})
```

Migration:

```bash
npx auth migrate
# or
npx auth generate
```

### Setup (client side)

```typescript
import { createAuthClient } from "better-auth/client"
import { phoneNumberClient } from "better-auth/client/plugins"

const authClient = createAuthClient({
    plugins: [
        phoneNumberClient()
    ]
})
```

### Send OTP

`POST /phone-number/send-otp`

```typescript
// Client
const { data, error } = await authClient.phoneNumber.sendOtp({
    phoneNumber: "+1234567890",
})

// Server
const data = await auth.api.sendPhoneNumberOTP({
    body: { phoneNumber: "+1234567890" },
})
```

### Verify phone number

`POST /phone-number/verify`

```typescript
// Client
const { data, error } = await authClient.phoneNumber.verify({
    phoneNumber: "+1234567890",
    code: "123456",
    disableSession: false,
    updatePhoneNumber: false,
})

// Server
const data = await auth.api.verifyPhoneNumber({
    body: {
        phoneNumber: "+1234567890",
        code: "123456",
        disableSession: false,
        updatePhoneNumber: false,
    },
})
```

Parameters:
- `phoneNumber` (string, required): the phone number to verify
- `code` (string, required): the OTP code
- `disableSession` (boolean, optional): prevent session creation after verification
- `updatePhoneNumber` (boolean, optional): update the logged-in user's phone number (requires an active session)

### Consume an OTP on the Server

For custom sign-up or account-linking flows, consume an OTP without creating or updating a user or session. This server-only API is exposed through `auth.api`; it registers no HTTP route and generates no `authClient` method.

```typescript
const result = await auth.api.consumePhoneNumberOTP({
    body: {
        phoneNumber: "+1234567890",
        code: "123456"
    }
})
```

It uses the same validation and consumption behavior as `verifyPhoneNumber` and does not add a stronger concurrency guarantee; if parallel redemption attempts must be strictly single-use, configure `verifyOTP` with a provider that atomically consumes accepted codes. Call it inside the server-side flow that uses the result (it returns no session or reusable proof of verification), validate inputs that do not depend on OTP verification first, and apply rate limiting if you expose it through your own public endpoint.

### Sign in with phone number

`POST /sign-in/phone-number`

```typescript
const { data, error } = await authClient.signIn.phoneNumber({
    phoneNumber: "+1234567890",
    password,
    rememberMe: true,
})
```

### Request password reset

`POST /phone-number/request-password-reset`

```typescript
const { data, error } = await authClient.phoneNumber.requestPasswordReset({
    phoneNumber: "+1234567890",
})
```

### Reset password

`POST /phone-number/reset-password`

```typescript
const { data, error } = await authClient.phoneNumber.resetPassword({
    otp: "123456",
    phoneNumber: "+1234567890",
    newPassword: "new-and-secure-password",
})
```

## Options / Props

| Option | Type | Default | Description |
|---|---|---|---|
| `otpLength` | number | 6 | Length of the OTP code |
| `sendOTP` | function | required | SMS-sending callback |
| `expiresIn` | number | 300 | OTP expiration (seconds) |
| `callbackOnVerification` | function | - | Callback fired after successful verification |
| `sendPasswordResetOTP` | function | - | Function to send the password-reset OTP |
| `phoneNumberValidator` | function | - | Custom validation function |
| `verifyOTP` | function | - | Custom OTP verification function (overrides internal logic) |
| `requireVerification` | boolean | false | Require phone verification before sign-in |
| `allowedAttempts` | number | 3 | Attempt limit for brute-force prevention |

### Custom OTP verification (Twilio integration example)

```typescript
verifyOTP: async ({ phoneNumber, code }, ctx) => {
    const isValid = await twilioClient.verify
        .services('YOUR_SERVICE_SID')
        .verificationChecks
        .create({ to: phoneNumber, code })
    return isValid.status === 'approved'
}
```

### Auto sign-up on verification

```typescript
signUpOnVerification: {
    getTempEmail: (phoneNumber) => `${phoneNumber}@my-site.com`,
    getTempName: (phoneNumber) => phoneNumber,
}
```

### DB schema (user table additional fields)

| Field | Type | Optional | Description |
|---|---|---|---|
| `phoneNumber` | string | Yes | The user's phone number |
| `phoneNumberVerified` | boolean | Yes | Verification state |

## Notes

- Do not `await` the `sendOTP` function during request processing. On serverless, use `waitUntil`
- When `requireVerification` is enabled, sign-in attempts by unverified users return a 401 error (PHONE_NUMBER_NOT_VERIFIED) and automatically send an OTP
- On exceeding the attempt limit, the OTP code is automatically deleted and a 403 status is returned
- A phone number is only set by verifying it: non-null updates through `updateUser` and a `phoneNumber` sent to a sign-up or sign-in route are rejected, and a number mapped from a social profile is not stored (including on account linking). Changing to a different number always requires OTP verification via `verify` with `updatePhoneNumber: true`
- Password reset also needs a verified number: no reset code is sent to an unverified number, and `resetPassword` returns a 400 error (PHONE_NUMBER_PENDING_VERIFICATION) without adding or changing a password
- Password reset: if the new password is rejected, the user can try again with the same OTP. If the reset fails after that, they may need a new one. See [Failed Password Resets](../authentication/email-password.md#failed-password-resets).
- With a custom `verifyOTP`, your provider usually spends the code when it checks it. If the reset fails after that for any reason, the user needs a new code.
- Source: https://www.better-auth.com/docs/plugins/phone-number (better-auth v1.7.32 docs)
