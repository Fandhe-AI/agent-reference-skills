# Workload federation for GitHub Apps

Public preview. A trusted GitHub Actions workflow uses its OpenID Connect (OIDC) token as a federated credential to authenticate as a GitHub App, so the app's private key does not need to be stored as a secret.

公式ドキュメント: https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/workload-federation-in-github-apps

## Signature / Usage

Example with `actions/create-github-app-token` (the action uses OIDC automatically when no private key is provided):

Adapted (not in the official docs): the action is pinned to the commit SHA of v3.5.0; the official example uses `@v3`.

```yaml
jobs:
  my-job:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      id-token: write
    steps:
      - id: app-token
        uses: actions/create-github-app-token@acaece7d8da19e4b5d04e168913c70a76932682e # v3.5.0
        with:
          client-id: ${{ vars.APP_CLIENT_ID }}
```

Calling a supported endpoint directly (official example):

```yaml
jobs:
  check-app-installation:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      id-token: write
    env:
      CLIENT_ID: ${{ vars.APP_CLIENT_ID }}
    steps:
      - name: Check the app's organization installation
        run: |
          OIDC_TOKEN=$(curl -sS -G \
            -H "Authorization: bearer $ACTIONS_ID_TOKEN_REQUEST_TOKEN" \
            --data-urlencode "audience=$GITHUB_SERVER_URL/login/oauth" \
            "$ACTIONS_ID_TOKEN_REQUEST_URL" | jq -r .value)

          INSTALLATION=$(curl -sS --fail-with-body \
            -H "Authorization: Bearer $OIDC_TOKEN" \
            "$GITHUB_API_URL/orgs/$GITHUB_REPOSITORY_OWNER/installation?client_id=$CLIENT_ID")

          echo "$INSTALLATION" | jq '{id, repository_selection, permissions}'

          if [ "$(echo "$INSTALLATION" | jq -r '.permissions.contents')" != "write" ]; then
            echo "::error::The app needs write access to repository contents."
            exit 1
          fi
```

## Options / Props

| Item | Description |
|---|---|
| App requirements | Owned by an organization and private ("Only on this account") |
| Issuer | GitHub Actions is the only supported issuer (`https://token.actions.githubusercontent.com` by default) |
| Who creates policies | Organization owners and GitHub App managers (app settings > Credentials > Workload federation) |
| Policy limit | Up to 10 per app. Each trusts one workflow file, in one repository, on one branch |
| Matched claims | `repository`, `ref`, `workflow_ref` (always the top-level workflow, so a reusable workflow cannot cover its callers), `event_name` (All events or Selected events), optional extra claims such as `job_workflow_ref` or `environment` |
| Token audience | `$GITHUB_SERVER_URL/login/oauth` |
| `client_id` query parameter | Required when authenticating with an OIDC token |
| Supported endpoints | Create an installation access token; get the authenticated app; get an organization, repository or user installation for the authenticated app |
| Action version | `actions/create-github-app-token` `v3` or pinned to v3.5.0 or later; use the `client-id` input (`app-id` does not support OIDC) and omit `private-key` |

## Notes

- A trusted workflow can use any of the app's permissions, so anyone who can edit the workflow or the code it runs can act as the app. Trust as few workflows as possible, protect trusted branches with rulesets, and grant the app only the permissions needed
- Prefer **Selected events** (for example `push` or `workflow_dispatch`). A branch condition alone does not exclude `pull_request_target`, `issue_comment` or `workflow_run`, which users without write access can trigger
- For sensitive apps, add the `environment` claim and configure deployment protection rules such as required reviewers
- By default the installation token has all permissions of the installation; the workflow `permissions` key only applies to `GITHUB_TOKEN`. Narrow it with `permission-*` inputs, such as `permission-contents: read`
- Other endpoints that apps authenticate to still need a JWT signed with the private key
- After all workflows have moved to OIDC, delete the private key secret
- An app with policies cannot be made public or transferred until the policies are deleted
- `401 Federated credential authentication failed`: the token probably matches no policy. If the workflow cannot get an OIDC token, check `id-token: write`. If the action asks for a private key, check that `client-id` is used and the action is `v3` or v3.5.0 or later
- Adapted from the official docs: the first example pins `actions/create-github-app-token` to the v3.5.0 commit SHA instead of `@v3`
- Pin the action to a full-length commit SHA, or lock it with a lockfile (see [lockfiles.md](../actions/lockfiles.md))
- Source: https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/workload-federation-in-github-apps (github/docs commit `19518d61`, fetched 2026-12-24)
- Source: https://docs.github.com/en/apps/creating-github-apps/registering-a-github-app/creating-a-workload-federation-policy-for-a-github-app (fetched 2026-12-24)

## Related

- [authentication.md](./authentication.md)
- [permissions-events.md](./permissions-events.md)
- [../actions/oidc.md](../actions/oidc.md)
