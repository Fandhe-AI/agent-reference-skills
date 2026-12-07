---
source: https://docs.grok.com/build/enterprise#authentication
---

# Enterprise: authentication

Grok Build supports four session authentication methods.

## Signature / Usage

For CI/CD and headless automation, set the `XAI_API_KEY` environment variable—no config file needed:

```bash
export XAI_API_KEY="xai-..."
grok -p "Review this diff" --output-format json --always-approve
```

For environments without a browser (SSH, containers, cloud devboxes), device code login follows RFC 8628:

```bash
grok login --device-auth
```

Grok prints a URL and a short user code. Complete login on any device with a browser.

On persistent developer workstations, you can instead bind a key to a specific model in `~/.grok/config.toml`:

```text
[model.grok-build]
api_key = "xai-..."

[models]
default = "grok-build"
```

Enterprise OIDC (organizations with a corporate identity provider such as Entra ID, Okta, Auth0):

```text
[auth.oidc]
issuer = "https://login.yourcompany.com"
client_id = "your-client-id"
```

External auth provider (an executable that produces a token on stdout):

```text
[auth]
auth_provider_command = "/usr/local/bin/your-auth-provider"
```

Restricting login methods (set in `requirements.toml`):

```text
[grok_com_config]
disable_api_key_auth = true
```

```text
[grok_com_config]
force_login_team_uuid = "<your-team-uuid>"
# Or allow several teams:
# force_login_team_uuid = ["<team-a-uuid>", "<team-b-uuid>"]
```

## Options / Props

| Method | Trigger | Refreshable | Best for |
| --- | --- | --- | --- |
| Browser OIDC | `grok login` (default) | Yes | Interactive terminals with a browser |
| Device code | `grok login --device-auth` | Yes | SSH sessions, containers, headless hosts |
| External auth provider | `auth_provider_command` in config | Yes | Corporate IdPs, custom token brokers |
| API key | `XAI_API_KEY` env var or `model.api_key` in config | No | Scripts, CI/CD, headless automation |

## Notes

- Safety: the `--always-approve` example skips permission prompts (`deny` rules and hooks still apply); use it only in disposable or sandboxed environments such as an ephemeral CI runner, and keep `XAI_API_KEY` in the CI secret store rather than in the command line.
- When multiple credentials are available, Grok resolves them per model: `model.api_key` > `model.env_key` > active session token > `XAI_API_KEY`.
- Enterprise OIDC can also be set via environment: `GROK_OIDC_ISSUER` and `GROK_OIDC_CLIENT_ID`. The flow uses PKCE and supports `refresh_token` grants for automatic renewal.
- The external auth command must print either a bare token string or JSON: `{"access_token": "...", "refresh_token": "...", "expires_in": 3600}` (`refresh_token` and `expires_in` are optional).
- Grok runs the command on two contracts and sets `GROK_AUTH_EXPIRED` to tell them apart. It is `1` on a background refresh over a credential Grok already holds: nobody is watching, and the command has a few seconds before Grok kills it—so mint silently or exit non-zero, never wait for input. It is unset on a sign-in, where a user is attached, the command's stderr is shown to them, and there are up to 300 seconds for a browser round trip or a device code. A command that exits promptly on `GROK_AUTH_EXPIRED=1` rather than prompting is what makes the handover to the sign-in screen fast.
- `disable_api_key_auth` forces interactive IdP login. The `xai.api_key` method is no longer offered or accepted, and at request time a first-party Grok API key is replaced with the IdP session token, so a leftover `XAI_API_KEY` or per-model key cannot skip SSO. Third-party (BYOK) endpoints keep working, since their `base_url` is not on `x.ai`; restrict those through your own provider IAM.
- `force_login_team_uuid` pins login to a team. The token's team principal must match the configured value, so a personal login or a login to the wrong team is rejected with an error and nothing is written to `auth.json`. You can set a single team UUID or a list, in which case any team in the list is allowed; an empty list rejects every login. Setting this also turns on `disable_api_key_auth`, because a bare API key does not carry team membership.
- The value is the team's UUID, which the access token carries as its login principal. Enforcement applies every time a session is issued or reused, including cached tokens and silent refreshes. A session that no longer complies is cleared, so the user has to log in again. Run `grok inspect` to check which login policy loaded.
- If you are migrating from Claude Code, `forceLoginMethod` maps to `disable_api_key_auth`, and `forceLoginOrgUUID` maps to `force_login_team_uuid`, which takes team UUIDs.
- Source: https://docs.grok.com/build/enterprise (retrieved 2026-12-07)

## Related

- [Terminal UI overview](https://docs.grok.com/build/overview)
- [Headless and scripting](./headless-scripting.md)
- [Enterprise configuration](./enterprise-configuration.md)
