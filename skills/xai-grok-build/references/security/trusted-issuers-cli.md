---
source: https://docs.grok.com/build/agents-window/security/trusted-issuers/cli
---

# Sign in to the CLI with a trusted issuer

A trusted issuer can sign a member in to the legacy CLI (`cursor-agent`) on a machine you run, with no browser login and no stored API key. The CLI uses the issuer's access token as its API key and acts as that member in the team that owns the issuer. Access tokens last at most an hour, so a long session needs a way to get the next one.

## Signature / Usage

Pass an access token as the API key (the SDK reads the same variable):

```bash
CURSOR_API_KEY="$ACCESS_TOKEN" cursor-agent -p "Summarize the open pull requests"
```

Token command output (one JSON object on standard output, exit status 0; `expires_in` is optional):

```json
{
  "client_id": "authority_client_EXAMPLE",
  "assertion": "SIGNED_ASSERTION_JWT",
  "expires_in": 900
}
```

Point the CLI at the command:

```bash
export CURSOR_TOKEN_COMMAND="/usr/local/bin/acme-token-helper --audience cli"
cursor-agent
```

Pass a refresh token:

```bash
export CURSOR_REFRESH_TOKEN="$REFRESH_TOKEN"
cursor-agent
```

## Options / Props

| Method | How it renews | Use it when |
| --- | --- | --- |
| Access token in `CURSOR_API_KEY` | It doesn't; the session ends when the token expires | A job finishes within the token's lifetime |
| Token command in `CURSOR_TOKEN_COMMAND` | The CLI runs your command again and exchanges a new signed assertion | The machine can reach your backend (default choice) |
| Refresh token in `CURSOR_REFRESH_TOKEN` | The CLI exchanges the refresh token with Grok Build | The machine can't run a token command; an admin must turn refresh tokens on |

If more than one is set, the CLI uses an API key first, then a token command, then a refresh token.

### Troubleshooting

| Message | Cause | What to do |
| --- | --- | --- |
| `Token command could not be started.` | The program wasn't found or can't be executed | Use an absolute path; check permissions |
| `Token command timed out after 10000ms.` | The command ran longer than 10 seconds | Speed up the backend call or add a timeout inside the command |
| `Token command output is not valid JSON.` | Output was not one JSON object | Print logs to standard error and only the JSON object to standard output |
| `Token command field assertion must be a non-empty string.` | A required field is missing or empty (the message names it) | Return `client_id` and `assertion` |
| `Trusted issuer exchange failed with HTTP 400 (invalid_grant).` | Grok Build refused the signed assertion | Look up the code in the Token exchange errors |
| `Trusted issuer refresh failed with HTTP 400 (invalid_grant).` | The refresh token expired, was replaced, or was revoked | Exchange a new signed assertion and pass the new refresh token |
| `The trusted issuer refresh credential can no longer be used. Sign in again before continuing.` | An earlier renewal was interrupted and the stored refresh token was refused | Exchange a new signed assertion and pass the new refresh token |
| `The rotated trusted issuer credential could not be stored. Sign in again before continuing.` | The CLI couldn't save the new refresh token | Fix access to the CLI's credential store, then start again with a new refresh token |

## Notes

- Prerequisites: a team's issuer (not an organization's) that allows On behalf of a member with the `cli:session` scope; a member of that team (or an admin of its organization); a backend that signs the assertion with `sub` set to the member's `user_...` ID and `cli:session` as the only scope.
- The session always runs in the team that owns the issuer; a request naming another team is refused. It can't add SSH keys, manage commit signing keys, create or update Origin apps, or add app signing keys.
- An expired token passed in `CURSOR_API_KEY` makes the CLI exit with `This API key or token has expired. Create a new API key, or obtain a new token from its issuer, and try again.`
- Token command rules: no shell (the string is split into program and arguments; pipes, redirects, and variable expansion don't work); clean environment (no Grok Build credential variables such as `CURSOR_API_KEY` or `CURSOR_TOKEN_COMMAND`); standard input closed and standard error discarded; at most 10 seconds and 64 KiB of output. You can also set `tokenCommand` in your user-level `cli-config.json`; a project's `tokenCommand` is ignored. The CLI keeps the access token in memory and reruns the command 5 minutes before expiry, or a quarter of the lifetime if shorter, and keeps using a still-valid token if renewal fails. Each run must return a newly signed assertion because each is accepted once; a refresh token in the exchange response is ignored.
- Refresh tokens: the CLI rotates and stores each new refresh token and removes `CURSOR_REFRESH_TOKEN` from its own environment; restarts with the same value continue from the stored token. Use one refresh token per machine; presenting a token another machine already replaced makes Grok Build revoke every token the issuer minted for that member. Renewed tokens carry every scope member mode allows. Each refresh token lasts at most 30 days; an admin selects Revoke grants to end them early (turning off Issue refresh tokens only pauses renewal). A refresh token is a bearer credential, so pass it through a secret store and keep it out of logs, images, and shell history.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/security/trusted-issuers/cli (retrieved 2026-12-07; product naming re-checked against the source 2026-12-10)

## Related

- [Trusted issuers](./trusted-issuers.md)
- [Token exchange](./trusted-issuers-token-exchange.md)
- [API keys and service tokens](./api-keys.md)
