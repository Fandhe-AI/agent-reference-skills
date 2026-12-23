<!-- source: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/authentication / last verified: 2026-12-23 -->

# CLI authentication options

Authenticate the `ant` CLI with interactive login, API keys, named profiles, and Workload Identity Federation.

## Signature / Usage

```bash
# Interactive OAuth login
ant auth login

# Remote host without a browser
ant auth login --no-browser

# Bind to a specific workspace and skip the picker
ant auth login --workspace-id wrkspc_01...

# Named profile
ant auth login --profile <profile-name>

# Admin scope
ant auth login --profile admin --admin
ant auth print-credentials --profile admin --access-token

# Remove the active profile's credentials, or every profile
ant auth logout
ant auth logout --all

# API key via environment variable
export ANTHROPIC_API_KEY=sk-ant-api03-...

# Check status
ant auth status

# Switch workspaces
ant profile activate other-ws
ant --profile other-ws models list
ANTHROPIC_PROFILE=other-ws ant models list

# Manage profiles
ant profile list
ant profile get --profile other-ws
ant profile set workspace_id wrkspc_01... --profile other-ws
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `--no-browser` | flag | Print the authorize URL and paste the returned code back into the terminal |
| `--workspace-id` | string | Bind the login directly to a workspace, skipping the browser picker |
| `--profile` | string | Named profile to create/use; if it doesn't exist, a new one is created |
| `--admin` | flag | Add the `org:admin` scope to the scopes a sign-in already requests |
| `--scope` | string | Request a specific OAuth scope |
| `--api-key-stdin` | flag | Override the API key for a single run by piping it to the command |
| `--access-token` | flag | Print a bearer token for `Authorization` headers (used with `print-credentials`) |

`ant profile set` writable keys: `workspace_id`, `base_url`, `organization_id`, `scope`, `client_id`, `console_url`.

## Notes

- Interactive login stores credentials under `$ANTHROPIC_CONFIG_DIR` (the OS-specific default is described in the WIF reference "Configuration directory"). Interactive login is intended for local development and scripting; for non-interactive workloads such as CI, servers, and containers, use Workload Identity Federation instead.
- API key: the CLI reads `ANTHROPIC_API_KEY`. To override the key for a single invocation, pass `--api-key-stdin` and pipe the key to the command. To point at a different API host, set `ANTHROPIC_BASE_URL` or pass `--base-url`.
- A key scoped to multiple workspaces (a personal or service account key) requires the workspace to be specified: set `ANTHROPIC_WORKSPACE_ID` (read automatically by the CLI) or pass `--workspace-id`. The value must be a `wrkspc_...` ID. Example: `ant messages create --workspace-id wrkspc_01... --model claude-opus-5-6 --max-tokens 1024 --message '{role: user, content: "Hello, Claude"}'`.
- `ant auth status` prints the credential source the CLI selected (API key environment variable, OAuth login, federation, or profile), the active profile, the workspace the active token is bound to, and the configuration directory paths. It reports status rather than performing a health check, so don't script against its exit status.
- An `ANTHROPIC_API_KEY` or `ANTHROPIC_AUTH_TOKEN` in the environment takes precedence over the active profile and over `ANTHROPIC_PROFILE` (`ant` prints a note on stderr); an explicit `--profile` takes precedence over both in the latest `ant`. Setting `workspace_id` with `ant profile set` records the target workspace but does not rebind already-issued credentials; run `ant auth login` again under that profile.
- Login writes credentials to `credentials/<profile>.json`; the first login for a profile also creates `configs/<profile>.json` and sets it active. `ant auth logout` removes the active profile's stored credentials (the profile keeps its organization and workspace); `ant auth logout --all` clears every profile, settings included.
- `org:admin` scope is granted only to organization members with admin, owner, or primary owner role, and grants organization-wide access ignoring any workspace binding.
- An interactive-login token is bound to a single workspace; use named profiles to work across multiple workspaces.
- After an admin session, remove the admin credential with `ant auth logout --profile admin` (or `--all` if you have no other profile).
- Claude Models on Google Cloud (Anthropic managed): the CLI uses Google Application Default Credentials; set `--google-cloud-project` / `--google-cloud-workspace-id` (or `ANTHROPIC_GOOGLE_CLOUD_PROJECT` / `ANTHROPIC_GOOGLE_CLOUD_WORKSPACE_ID`), leave competing credentials unset, and confirm with `ant auth status` that the `Google Cloud` row is `(active)`.
- Source: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/authentication (retrieved 2026-12-23).
- This is the CLI for the Claude API (platform.claude.com). It is a different product from the Claude Code CLI (see anthropic-claude-code).

## Related

- [CLI quickstart](./cli-quickstart.md)
- [Using the CLI](./cli-using.md)
- [CLI scripting and automation](./cli-scripting.md)
