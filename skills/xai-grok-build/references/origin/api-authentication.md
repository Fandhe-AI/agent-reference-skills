---
source: https://docs.grok.com/build/agents-window/api/origin
---

# Origin API authentication

Send REST credentials with the Bearer scheme. Apps use app JWTs and installation access tokens; users use the Origin CLI.

## Signature / Usage

```bash
curl --request GET \
  --url https://api.cursor.com/v1/origin/repos/OWNER_SLUG/REPO_NAME \
  --header "Authorization: Bearer $ORIGIN_BEARER_TOKEN"
```

Generate an app signing key (register only the public key):

```bash
openssl genpkey -algorithm ED25519 -out origin-app-private.pem
openssl pkey -in origin-app-private.pem -pubout -out origin-app-public.pem
```

App JWT header and claims (set `iss` and `kid` to the app ID; lifetime approximately five minutes):

```json
{
  "alg": "EdDSA",
  "kid": "app_01...",
  "typ": "JWT"
}
```

```json
{
  "iss": "app_01...",
  "aud": "origin-apps",
  "iat": 1782928800,
  "exp": 1782929100
}
```

```text
Authorization: Bearer APP_JWT
```

Installation access token (begins with `oit_`): call `POST /app/installations/{installationId}/access_tokens` with an app JWT.

```text
Authorization: Bearer oit_...
```

Git over HTTPS (HTTP Basic, username `x-access-token`, password the installation token; Bearer is rejected):

Adapted (not in the official docs): the helper is in single quotes, so the token is read from the exported `INSTALLATION_TOKEN` when Git runs the helper, instead of being expanded into the `git` command line (where it is visible in the process list) and parsed by the shell a second time; the leading empty `-c credential.helper=` clears helpers from the user's Git config (such as `store`), so the token is not saved to disk.

```bash
export INSTALLATION_TOKEN
git -c credential.helper= -c credential.helper='!f() { echo username=x-access-token; printf "password=%s\n" "$INSTALLATION_TOKEN"; }; f' \
  clone "https://origin.cursor.com/OWNER_SLUG/REPO_NAME.git"
```

User-authenticated CLI requests:

```bash
origin auth login
origin api /repos/OWNER_SLUG/REPO_NAME/pulls
```

```bash
export CURSOR_API_KEY="YOUR_PERSONAL_USER_API_KEY"
origin api /repos/OWNER_SLUG/REPO_NAME/pulls
```

Discovery and signing keys:

```bash
curl https://api.cursor.com/v1/origin/.well-known/openid-configuration
```

```json
{
  "issuer": "https://api.cursor.com/v1/origin",
  "jwks_uri": "https://api.cursor.com/v1/origin/keys",
  "response_types_supported": ["id_token"],
  "subject_types_supported": ["public"],
  "id_token_signing_alg_values_supported": ["EdDSA"]
}
```

```bash
curl https://api.cursor.com/v1/origin/keys
```

```json
{
  "keys": [
    {
      "kty": "OKP",
      "crv": "Ed25519",
      "use": "sig",
      "alg": "EdDSA",
      "kid": "origin-key-id",
      "x": "PUBLIC_KEY_MATERIAL"
    }
  ]
}
```

## Notes

- Grok Build API keys are not Origin Bearer tokens. Use the Origin CLI (which exchanges a personal user API key from Grok Dashboard API Keys for a short-lived access token). Never put a Grok Build API key in the `Authorization` header.
- An app holds up to 10 active signing keys. The private key must stay secret; Grok Build stores only the public key.
- An installation token expires at most 15 minutes after creation and never later than the app JWT that requested it (a five-minute JWT yields a token of at most five minutes). Read `expiresAt`. Removing the installation or deleting the app invalidates tokens (`401`). A token can be attenuated to fewer `scopes` or `repositoryIds`; empty or omitted arrays inherit the full grant.
- Git: clone/fetch/pull need `repository:contents:read`; push needs `repository:contents:write` and an eligible owner (user on Premium/Super/Ultra or legacy Start/Pro/Pro Student/Pro+/Ultra; team with an active paid plan, not Privacy Mode (Legacy), Origin not turned off), otherwise `403`. Embedding the token in the clone URL stores it in `.git/config` (see the Omitted line below); use the credential helper form instead. Git meters its own budget (`X-RateLimit-Resource` is `git`).
- JWKS cache: `/keys` sends `Cache-Control: public, max-age=600, stale-if-error=600`; keys rotate weekly. Webhook signatures carry no key ID (try each key); receipts carry `kid`.
- To act as a namespace member instead of the app, mint an installation user token (see acting-as-users).
- Adapted from the official docs: the source writes `git -c credential.helper="!f() { echo username=x-access-token; echo password=${INSTALLATION_TOKEN}; }; f"`; the double quotes put the token on the `git` command line and the helper's shell parses it again, so the example single-quotes the helper and reads the exported variable. `credential.helper` is multi-valued, so the example first resets it with an empty `-c credential.helper=`; otherwise a configured `store` helper would also save the installation token in plain text.
- Omitted: the source also clones with the token in the URL (`git clone "https://x-access-token:${INSTALLATION_TOKEN}@origin.cursor.com/OWNER_SLUG/REPO_NAME.git"`) and then strips it with `git remote set-url origin "https://origin.cursor.com/OWNER_SLUG/REPO_NAME.git"`; the token is visible in the process list during the clone and stays in `.git/config` if the second step does not run, so only the credential helper form is shown.
- Source: https://docs.grok.com/build/agents-window/api/origin (retrieved 2026-12-07)

## Related

- [Installation](./api-installation.md)
- [Acting on behalf of users](./api-acting-as-users.md)
- [Scopes](./api-scopes.md)
