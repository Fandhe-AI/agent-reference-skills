# Desktop Native Sign-In (RFC 8252)

How the Hermes Desktop app signs in to a gated machine using the system browser and PKCE, with no embedded webview and no session cookies, and how Hermes Cloud accounts and machines are signed in.

## Signature / Usage

Flow (the machine brokers between the desktop app and Nous Portal):

```
Desktop app                Machine (/auth/native/*)          Nous Portal (IDP)
   │ 1. open loopback 127.0.0.1:<random port>
   │ 2. system browser ─►  /auth/native/authorize
   │    (PKCE challenge)    (starts the normal PKCE login) ─► /oauth/authorize
   │                        ◄──── code ──── /auth/callback ◄──┘
   │                        3. mint one-time machine code
   │ ◄─ 302 127.0.0.1/cb?code=… ─┘
   │ 4. POST /auth/native/token (code + PKCE verifier)
   │ ◄─ 5. { access_token, refresh_token, expires_at } ───────┘
   │ 6. store in local token store; use Bearer for REST + WS tickets
```

## Options / Props

Capability detection via public `/api/status` `auth_flows`:

| `auth_flows` value | Meaning |
|--------------------|---------|
| `["cookie", "native_pkce"]` | Native sign-in supported; app uses it when at least one advertised provider is not password-only |
| `["cookie"]` | Legacy only; embedded webview |
| (field absent) | Older machine; embedded webview |

Endpoints (public, pre-auth bootstrap):

| Name | Description |
|------|-------------|
| `GET /auth/native/authorize` | Starts the brokered PKCE login |
| `POST /auth/native/token` | Exchanges loopback code + verifier for tokens |
| `POST /auth/native/refresh` | Rotates tokens from the refresh token |

## Notes

- Native sign-in is the default when the machine supports it; embedded sign-in (captures the machine's session cookie) is the legacy fallback for older machines. If native sign-in fails locally (e.g. loopback listener blocked), the app reports the error instead of opening a second, embedded sign-in window; one sign-in click opens at most one window.
- Tokens are stored as owner-only files in the app's user-data directory, optionally encrypted with the OS keychain (Electron `safeStorage`; Settings -> Machines toggle). REST calls and WebSocket tickets use `Authorization: Bearer`.
- PKCE (RFC 7636) protects the loopback hop; the one-time machine code is single-use, short-lived, and useless without the verifier.
- Token lifecycle: short-lived access token; rotating refresh token via `/auth/native/refresh`; terminal expiry (expired / revoked / reuse-detected) clears tokens and prompts sign-in; sign out closes the selected login's chats in this Desktop window and blocks reconnects until you sign in again here; it removes the saved native login only if it still matches, or clears the session cookie for a cookie-only login (other windows keep their chats). An updated gateway ends that named native login (renewed tokens and open connections included); an offline or older gateway, or a login from before the update, makes Desktop report that remote sign-out could not be confirmed.
- Operators: available automatically on any gated machine with an interactive session provider; no configuration. OAuth providers (bundled Nous) broker the upstream redirect; password providers (bundled basic-auth) can land a native client's system browser on the machine's `/login` form (OS password managers can autofill), but Hermes Desktop itself currently chooses its embedded login window when every advertised provider is password-only. Token-only credentials (e.g. drain) do not advertise `native_pkce`.
- Remote machine form: the sign-in button (**Sign in with `<provider>`**, or the generic **Sign in** on a password-only machine) picks the flow by capability probe: `native_pkce` plus a non-password provider runs the system-browser PKCE flow; a password-only backend uses the embedded login window rendering the same `/login` form.

### Hermes Cloud

Hermes Cloud machines live on **Settings -> Machines -> Hermes Cloud**, which works the same in the Desktop app and in the Webapp because the Nous account is held by Hermes itself, not by the app window. In Desktop it is the Nous sign-in of this computer's Hermes (the local machine), which must already be running; in the Webapp it is the Nous sign-in of the Hermes serving the page.

- Account: any Nous sign-in of that Hermes (`hermes auth add nous`, the setup wizard, or the Providers page) lists every machine on the account; sign out with `hermes auth logout nous`. Opening and starting machines needs the `cloud_agents:manage` permission, requested at sign-in; an older login shows **Sign in again**. Hermes running on a Hermes Cloud machine never asks for it. Signing out or switching account removes connections saved automatically for the previous account; connections saved by hand stay.
- Machines: every machine with a dashboard is saved as a connection (a machine no longer listed is shown as missing, never deleted). Sleeping machines wake when opened, messaged, or chosen with **Use machine** (background polling is held back); a stopped machine is started from the Portal. When the Webapp is served by a Hermes Cloud machine it is shown as **This device**. Connecting needs no second sign-in: Hermes trades the account sign-in for a short-lived pass scoped to that machine and renews it.
- Source: https://hermesagent.com/docs/guides/desktop-native-signin (v1.0.3, retrieved 2026-12-13; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

## Related

- [desktop](../user-guide/desktop.md)
- [oauth-over-ssh](./oauth-over-ssh.md)
- [run-hermes-with-nous-portal](./run-hermes-with-nous-portal.md)
