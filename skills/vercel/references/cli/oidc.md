# Vercel CLI OIDC for CI/CD

Run Vercel CLI from an external CI/CD provider, such as GitHub Actions, without storing a long-lived access token: exchange the OIDC token the provider issues to each job for a short-lived Vercel CLI access token (Workload Identity Federation).

## Signature / Usage

Create a Vercel CLI policy that allows the workload, then add the team and project IDs as repository variables:

```bash title="terminal"
vercel oidc-policies create --name deploy-web \
  --issuer https://token.actions.githubusercontent.com \
  --claim aud=https://github.com/acme --claim repository=acme/web \
  --command deploy --command "env pull (production)" \
  --project web
```

```bash title="terminal"
gh variable set VERCEL_ORG_ID --body "team_your-team-id"
gh variable set VERCEL_PROJECT_ID --body "prj_your-project-id"
```

GitHub Actions, with `vercel/authenticate-cli-action` before any step that runs Vercel CLI:

```yaml title=".github/workflows/deploy.yml" {7-9,19-22}
name: Deploy

on:
  push:
    branches: [main]

permissions:
  contents: read
  id-token: write

jobs:
  deploy:
    runs-on: ubuntu-latest
    env:
      VERCEL_PROJECT_ID: ${{ vars.VERCEL_PROJECT_ID }}
    steps:
      - uses: actions/checkout@08c6903cd8c0fde910a37f88322edcfb5dd907a8 # v5.0.0

      - name: Authenticate Vercel CLI
        uses: vercel/authenticate-cli-action@1d60c0e74a487523ecfe0345df7d8045e187d70a # v1.0.0
        with:
          team: ${{ vars.VERCEL_ORG_ID }}

      - run: npm install --global vercel@latest

      - run: vercel deploy
```

Any provider, exchanging the token with `curl`:

```bash title="exchange-oidc-token.sh"
# $OIDC_TOKEN: the OIDC token issued by your CI/CD provider
# $VERCEL_ORG_ID: your Vercel team ID (team_…)
# $VERCEL_PROJECT_ID: your Vercel project ID (prj_…)

export VERCEL_TOKEN=$(curl -sS -f -X POST https://api.vercel.com/login/oauth/token \
  --data "grant_type=urn:ietf:params:oauth:grant-type:token-exchange" \
  --data "client_id=cl_HYyOPBNtFMfHhaUn9L4QPfTZz6TP47bp" \
  --data "subject_token_type=urn:ietf:params:oauth:token-type:id_token" \
  --data "requested_token_type=urn:ietf:params:oauth:token-type:access_token" \
  --data-urlencode "team_id_or_slug=$VERCEL_ORG_ID" \
  --data-urlencode "subject_token=$OIDC_TOKEN" \
  | jq -r '.access_token')
export VERCEL_ORG_ID
export VERCEL_PROJECT_ID

vercel deploy
```

```bash title="get-github-oidc-token.sh"
export OIDC_TOKEN=$(curl -sS -f -G \
  -H "Authorization: bearer $ACTIONS_ID_TOKEN_REQUEST_TOKEN" \
  "$ACTIONS_ID_TOKEN_REQUEST_URL" \
  | jq -r '.value')
```

## Options / Props

Inputs of `vercel/authenticate-cli-action`:

| Input | Required | Description |
| --- | --- | --- |
| `team` | Yes | Team ID (`team_…`), exported as `VERCEL_ORG_ID`; a team slug fails |
| `audience` | No | Custom audience for the GitHub OIDC token's `aud` claim; must match the policy |
| `policy` | No | ID of the Vercel CLI policy to use, when more than one could match the workflow |

## Notes

- The policy describes which workloads may authenticate (for example a repository, workflow, or branch) and which `vercel` commands and projects they may use. Every policy must match the `aud` claim plus at least one claim that identifies the workload. Without `--project`, the policy applies to all projects
- Permissions are command-based, not command-restricted: each command maps to scopes and the token gets the union, so enabling one command can enable others (shown as **implicitly enabled**; `vercel oidc-policies inspect` lists the scopes). Read-write scopes include read access. Narrow both the commands and the project scope
- The token belongs to the team, not a member. It expires after 10 minutes by default (a policy can set up to 1 hour) and cannot be refreshed
- The CLI needs the team ID in `VERCEL_ORG_ID` (not a slug). With `VERCEL_ORG_ID` set, also set `VERCEL_PROJECT_ID` or pass `--project` to `vercel deploy`, otherwise the command exits with code `1` even in a linked directory. Use repository variables, not secrets, for these IDs
- The job needs the `id-token: write` permission; grant it only to jobs that need it
- If several policies match, the exchange fails with `Multiple OIDC policies matched.`; narrow the claims, or pass the policy ID (`policy` input, or `--data-urlencode "policy_id=$POLICY_ID"`); `vercel oidc-policies list --app vercel-cli` shows the IDs
- This page is about authenticating the CLI. Managing the policies themselves is the `vercel oidc-policies` command (see oidc-policies.md)
- Source: https://vercel.com/docs/cli/oidc (fetched 2026-12-24)

## Related

- [oidc-policies.md](./oidc-policies.md)
- [global-options.md](./global-options.md)
- [login.md](./login.md)
