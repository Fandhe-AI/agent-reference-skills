---
source: https://docs.slack.dev/tools/deno-slack-sdk/guides/integrating-with-services-requiring-external-authentication
---

# External authentication (OAuth2)

Define an OAuth2 provider, store its client secret with the CLI, and receive a token ID in custom functions.

## Signature / Usage

Redirect URL to give the provider:

```
https://oauth2.slack.com/external/auth/callback
```

(excerpt: `DefineOAuth2Provider` and `Schema` are imported from `deno-slack-sdk/mod.ts`)

```js
const GoogleProvider = DefineOAuth2Provider({
  provider_key: "google",
  provider_type: Schema.providers.oauth2.CUSTOM,
  options: {
    provider_name: "Google",
    authorization_url: "https://accounts.google.com/o/oauth2/auth",
    token_url: "https://oauth2.googleapis.com/token",
    client_id: "<your_client_id>.apps.googleusercontent.com",
    scope: [
      "https://www.googleapis.com/auth/spreadsheets.readonly",
      "https://www.googleapis.com/auth/userinfo.email",
      "https://www.googleapis.com/auth/userinfo.profile",
    ],
    authorization_url_extras: {
      prompt: "consent",
      access_type: "offline",
    },
    identity_config: {
      url: "https://www.googleapis.com/oauth2/v1/userinfo",
      account_identifier: "$.email",
      http_method_type: "GET",
    },
    use_pkce: false,
  },
});
```

(excerpt: one property of `Manifest`; `GoogleProvider` is imported from its definition file)

```js
  externalAuthProviders: [GoogleProvider],
```

Deploy once, then add the secret with `slack external-auth add-secret --provider google --secret <client-secret>` and create a token:

```zsh
slack deploy
```

```
slack external-auth add
```

Take the token in a function and exchange the ID (excerpts of the input definition and the handler):

```js
      googleAccessTokenId: {
        type: Schema.slack.types.oauth2,
        oauth2_provider_key: "google",
      },
```

Adapted (not in the official docs): the failure check reads `ok` instead of `error`, and the message is shortened.

```js
    const tokenResponse = await client.apps.auth.external.get({
      external_token_id: inputs.googleAccessTokenId,
    });
    if (!tokenResponse.ok) {
      return { error: `Failed to get the external token: ${tokenResponse.error}` };
    }
```

Choose whose account a workflow step uses (excerpt; `SampleWorkflow` and `SampleFunctionDefinition` are defined elsewhere):

```js
const sampleFunctionStep = SampleWorkflow.addStep(SampleFunctionDefinition, {
  user: SampleWorkflow.inputs.user,
  googleAccessTokenId: {
    credential_source: "END_USER"
  },
});
```

## Options / Props

| Provider field | Required | Description |
| --- | --- | --- |
| `provider_key` | yes | Unique; changing it deletes the provider |
| `provider_type` | yes | Only `Schema.providers.oauth2.CUSTOM` |
| `options` | yes | Settings below |

| `options` field | Required | Description |
| --- | --- | --- |
| `provider_name`, `client_id` | yes | Name and client ID |
| `authorization_url`, `token_url` | yes | Consent and code exchange endpoints |
| `scope` | yes | Array of scopes |
| `identity_config` | yes | User identity lookup |
| `token_url_config` | no | `use_basic_auth_scheme` (default `false`) |
| `authorization_url_extras` | no | Extra query parameters |
| `use_pkce` | no | Default `false` |

| `identity_config` field | Required | Description |
| --- | --- | --- |
| `url`, `account_identifier` | yes | Endpoint and identity field |
| `headers` | no | Extra headers (`Authorization` is set by Slack) |
| `http_method_type` | no | `GET` (default) or `POST` |
| `body` | no | Used with `POST` |

| `credential_source` | Behavior |
| --- | --- |
| `END_USER` | The runner connects their own account; link triggers only |
| `DEVELOPER` | A collaborator's account, chosen via `slack external-auth select-auth` |

| Command or call | Effect |
| --- | --- |
| `slack external-auth remove` (`--all`, `--provider`) | Delete stored tokens |
| `client.apps.auth.external.get` with `force_refresh: true` | Refresh the token (default `false`) |
| `client.apps.auth.external.delete` | Delete a token; workflows using it stop working |

| Error | Cause |
| --- | --- |
| `access_token_exchange_failed` | `token_url` returned an error |
| `external_user_identity_not_found` | `account_identifier` missing from the response |
| `invalid_identity_config_response`, `invalid_token_response` | Bad response from those URLs |
| `no_refresh_token` | Nothing to refresh with |
| `oauth2_callback_error`, `oauth2_exchange_error` | Provider error during the flow |
| `scope_mismatch_error` | No token matches the provider `scope` |
| `token_not_found` | No token for this user and provider |
| `provider_not_found` | Provider missing from `externalAuthProviders` |
| `internal_error`, `missing_client_secret` | Slack-side error; secret problem |

## Notes

- A function that calls the provider's API with `fetch` needs that host in the manifest's `outgoingDomains`.
- Deleting a token only removes Slack's reference; it is not revoked at the provider.
- A provider with active tokens cannot be deleted.
- If one Slack user's several provider accounts resolve to an identical external user ID, the stored token gets replaced.
- Each collaborator selects only their own account; after removing it, run `select-auth` again.
- Keep client secrets out of source files. External auth logs appear in `slack activity`.
- Source inconsistencies: `missing_client_secret` is described as a secret being "found"; the per-provider removal command is printed with a stray `--<app_name>`.
- Not from the official page: `add-secret --secret` puts the client secret on the command line; pass it from an environment variable.

## Related

- [Custom functions](./functions.md)
- [Workflows](./workflows.md)
- [Security and admin approval](./security-and-admin-approval.md)
