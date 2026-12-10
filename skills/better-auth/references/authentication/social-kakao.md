# Kakao

A social authentication provider for East Asian users, particularly popular in South Korea.

## Signature / Usage

```typescript
import { betterAuth } from "better-auth"

export const auth = betterAuth({
    socialProviders: {
        kakao: {
            clientId: process.env.KAKAO_CLIENT_ID as string,
            clientSecret: process.env.KAKAO_CLIENT_SECRET as string,
        },
    },
})
```

```typescript
import { createAuthClient } from "better-auth/client"
const authClient = createAuthClient()

const signIn = async () => {
    const data = await authClient.signIn.social({
        provider: "kakao"
    })
}
```

### Sign in with an ID token

```typescript
import { betterAuth } from "better-auth"

export const auth = betterAuth({
    socialProviders: {
        kakao: {
            clientId: [
                process.env.KAKAO_REST_API_KEY as string,
                process.env.KAKAO_NATIVE_APP_KEY as string,
            ],
            clientSecret: process.env.KAKAO_CLIENT_SECRET as string,
        },
    }
})
```

```typescript
const data = await authClient.signIn.social({
    provider: "kakao",
    idToken: {
        token: kakaoIdToken, // ID token from the Kakao SDK
    },
})
```

### Skip the default scopes

```typescript
import { betterAuth } from "better-auth"

export const auth = betterAuth({
    socialProviders: {
        kakao: {
            clientId: process.env.KAKAO_CLIENT_ID as string,
            clientSecret: process.env.KAKAO_CLIENT_SECRET as string,
            disableDefaultScope: true,
            scope: ["profile_image", "profile_nickname"],
        },
    }
})
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `clientId` | string \| string[] | Your Kakao [REST API key](https://developers.kakao.com/docs/en/app-setting/app#rest-api-key), from the [Kakao Developer Portal](https://developers.kakao.com). For ID token sign-in, add the native app key as a second entry and keep the REST API key first (the redirect flow uses the first key) |
| `clientSecret` | string | Kakao [client secret](https://developers.kakao.com/docs/en/app-setting/app#client-secret). Kakao enables it by default, so `clientSecret` must be configured |
| `disableDefaultScope` | boolean | Skip the default scopes; list the scopes you still need under `scope` |
| `scope` | string[] | Additional scopes. If OpenID Connect is enabled for your app, add `openid` to receive an ID token in the redirect flow as well |

## Notes

- Redirect URL, configured in the Kakao Developer Portal:
  - Local development: `http://localhost:3000/api/auth/callback/kakao`
  - Production: update to your application's actual domain
- **Default Scopes**: `account_email`, `profile_image`, `profile_nickname`
- **Email Access Requirement**: retrieving `account_email` is available for **Biz Apps** and **test apps**. For scope details, consult the [Kakao Login utilization documentation](https://developers.kakao.com/docs/en/kakaologin/utilize#scope-user). (Changed in the v1.7.30 docs: the v1.7.23 docs said only Biz Apps, "an app that has completed business verification".)
- **ID token sign-in**: enable [OpenID Connect](https://developers.kakao.com/docs/en/kakaologin/prerequisite#kakao-login-oidc) in the Kakao Developers console. ID tokens from the native SDKs (Android, iOS, Flutter) are issued for the app key used to initialize the SDK, so add the native app key to `clientId`. The user is created from the ID token claims (`sub`, `nickname`, `picture`, `email`); the ID token has no email verification status, so `emailVerified` is `false`, and an existing user with the same email is linked only when Kakao is one of the trusted providers (forced linking, see `concepts/users-accounts.md`).
- **`KOE205`**: Kakao returns it when the authorization request includes a scope that is not enabled for your app. Enable the scope in the Kakao Developers console, or change the requested scopes.
- **`email_not_found`**: Kakao returns no email when `account_email` is not requested or the user does not grant it; ID token sign-in fails with `USER_EMAIL_NOT_FOUND` for the same reason. Add a fallback with `mapProfileToUser` (see `concepts/oauth.md`, Handling Providers Without Email).
- Source: https://www.better-auth.com/docs/authentication/kakao (better-auth v1.7.30 docs)

## Related

- [Social Providers Common](./social-providers-common.md)
