# Email & Password

Built-in authenticator that does not require external provider credentials.

## Signature / Usage

```typescript
import { betterAuth } from "better-auth";

export const auth = betterAuth({
  emailAndPassword: {
    enabled: true,
  },
});
```

### Sign Up

```typescript
const { data, error } = await authClient.signUp.email({
  name: "John Doe",
  email: "john.doe@example.com",
  password: "password1234",
  image: "https://example.com/image.png",
  callbackURL: "https://example.com/callback",
});
```

### Sign In

```typescript
const { data, error } = await authClient.signIn.email({
  email: "john.doe@example.com",
  password: "password1234",
  rememberMe: true,
  callbackURL: "https://example.com/callback",
});
```

### Sign Out

```typescript
await authClient.signOut({
  fetchOptions: {
    onSuccess: () => {
      router.push("/login");
    },
  },
});
```

### Change Password (authenticated users)

```typescript
const { data, error } = await authClient.changePassword({
  newPassword: "newpassword1234",
  currentPassword: "oldpassword1234",
  revokeOtherSessions: true,
});
```

### Request Password Reset

```typescript
const { data, error } = await authClient.requestPasswordReset({
  email: "john.doe@example.com",
  redirectTo: "https://example.com/reset-password",
});
```

### Complete Password Reset

```typescript
const { data, error } = await authClient.resetPassword({
  newPassword: "password1234",
  token, // from URL parameter
});
```

### Email Verification Configuration

```typescript
export const auth = betterAuth({
  emailVerification: {
    sendVerificationEmail: async ({ user, url, token }, request) => {
      void sendEmail({
        to: user.email,
        subject: "Verify your email address",
        text: `Click the link to verify your email: ${url}`,
      });
    },
  },
  emailAndPassword: {
    requireEmailVerification: true,
  },
});
```

Better Auth also calls `sendVerificationEmail` to verify a [change of email address](#change-email). In this case, `user.email` is the **new** address. The callback has no separate field to distinguish an email change from sign-up.

### Change Email

Set `user.changeEmail.enabled` to `true` to let signed-in users change their email address. By default, only the new address receives a verification link.

See [Change Email](../concepts/users-accounts.md#changing-email) for the full setup and how to require confirmation from the current address.

### Password Reset Configuration

```typescript
emailAndPassword: {
  enabled: true,
  sendResetPassword: async ({ user, url, token }, request) => {
    void sendEmail({
      to: user.email,
      subject: "Reset your password",
      text: `Click the link to reset your password: ${url}`,
    });
  },
  onPasswordReset: async ({ user }, request) => {
    // Avoid logging PII such as email addresses
    console.log(`Password reset completed for user ${user.id}`);
  },
}
```

### Revoking Sessions on Password Reset

By default, other active sessions are **not** revoked when a user resets their password. To revoke all user sessions on password reset, set `revokeSessionsOnPasswordReset` to `true`:

```ts
export const auth = betterAuth({
  emailAndPassword: {
    enabled: true,
    revokeSessionsOnPasswordReset: true,
    sendResetPassword: async ({ user, url, token }, request) => {
      // your email sending logic
    },
  },
});
```

With [secondary storage](../concepts/database.md#secondary-storage), if removing the stored sessions fails, the request returns an error, but the new password is kept and those sessions can stay valid until they expire.

### Failed Password Resets

If the new password is rejected, the user can try again with the same reset link.

If the new password can't be saved, the old one stays in place. The rest depends on whether your database adapter uses [transactions](../concepts/database.md#transactions):

- **With transactions**: Existing sessions stay active, and the same link still works. With secondary storage, the link only works again if you set `verification.storeInDatabase: true`.
- **Without transactions**: The user needs a new link. If `revokeSessionsOnPasswordReset` is enabled, their sessions may already be revoked.

### Custom Password Hashing

Better Auth uses scrypt by default. To use a custom algorithm (e.g., Argon2):

```typescript
import { hash, verify } from "@node-rs/argon2";

export const auth = betterAuth({
  emailAndPassword: {
    enabled: true,
    password: {
      hash: (password) => hash(password),
      verify: ({ hash: hashed, password }) => verify(hashed, password),
    },
  },
});
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `enabled` | boolean | Enable email/password authentication |
| `disableSignUp` | boolean | Disable user registration |
| `minPasswordLength` | number | Minimum password length (default: 8) |
| `maxPasswordLength` | number | Maximum password length (default: 128) |
| `sendResetPassword` | function | Email sending handler for password resets |
| `onPasswordReset` | function | Callback triggered after a user's password is reset. Runs after the new password is saved and, when `revokeSessionsOnPasswordReset` is enabled, after sessions are revoked |
| `onExistingUserSignUp` | function | Callback when signup attempted with existing email |
| `autoSignIn` | boolean | Auto sign-in after signup |
| `requireEmailVerification` | boolean | Require email verification before email/password login (does not gate social sign-in) |
| `revokeSessionsOnPasswordReset` | boolean | Revoke all of the user's sessions when resetting the password. For database sessions, revocation and the password change run in one transaction when transactions are enabled for the adapter; secondary-storage sessions are removed after commit, best-effort |
| `resetPasswordTokenExpiresIn` | number | Token expiration time |
| `password` | object | Custom hashing algorithm configuration |

## Notes

- Default password length: minimum 8, maximum 128 characters
- Avoid awaiting the email sending function to prevent timing attacks
- Email enumeration protection: returns identical responses whether email exists or not when verification is required
- No external OAuth credentials needed
- Use `customSyntheticUser` option when plugins add user fields (e.g. admin, two-factor, phone-number) so the synthetic sign-up response is indistinguishable from a real one
- `requireEmailVerification` applies only to email and password sign-in and requires `sendVerificationEmail`. Social sign-in is not gated by it; it has its own opt-in per-provider `requireEmailVerification`. With it enabled, signing up with an existing email returns a success response instead of an error (enumeration protection).
- `onPasswordReset` runs after the new password is saved (and after session revocation when enabled). If the callback throws, the request returns an error but the reset has already taken effect.
- Adapter support for transactions: the Drizzle and Prisma adapters use them only with `transaction: true`, and neither Cloudflare D1 nor a standalone MongoDB server supports them (see [drizzle](../adapters/drizzle.md), [prisma](../adapters/prisma.md), https://www.better-auth.com/docs/adapters/mongo).
- The official option table still says that sessions in secondary storage are removed after commit on a best-effort basis, while the 1.7.32 prose says a failed removal makes the request return an error (the new password is kept).
- Source: https://www.better-auth.com/docs/authentication/email-password (better-auth v1.7.32 docs)
- Custom `password.hash` / `password.verify` are wrapped to match Better Auth's signatures: `hash(password)` and `verify({ hash, password })`; the official sample passes undefined helper names directly (Adapted from the official docs)
- `onPasswordReset` logs the user id instead of the email address to avoid logging PII; `afterEmailVerification` is treated the same in concepts/email.md (Adapted from the official docs)

## Related

- [Social Providers Common](./social-providers-common.md)
