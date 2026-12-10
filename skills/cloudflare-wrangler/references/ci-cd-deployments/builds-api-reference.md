---
source: https://developers.cloudflare.com/workers/ci-cd/builds/api-reference/
---

# Workers Builds API

Use the Workers Builds REST API to connect a Worker to a Git repository, manage build settings and Previews, and monitor builds.

## Signature / Usage

Get the Worker tag (the API identifies Workers by immutable `tag`, appearing as `script_tag`, not by name):

```bash
curl -s "https://api.cloudflare.com/client/v4/accounts/{account_id}/workers/scripts" \
  --header "Authorization: Bearer <API_TOKEN>" \
  | jq '.result[] | {name: .id, tag: .tag}'
```

Connect a Worker to a repository:

```bash
curl -s "https://api.cloudflare.com/client/v4/accounts/{account_id}/builds/workers" \
  --header "Authorization: Bearer <API_TOKEN>" \
  --header "Content-Type: application/json" \
  --request POST \
  --data '{
    "script_tag": "<WORKER_TAG>",
    "git_repository": {
      "provider_type": "github",
      "provider_account_id": "<GITHUB_USER_ID>",
      "provider_account_name": "<GITHUB_USERNAME>",
      "repo_id": "<GITHUB_REPO_ID>",
      "repo_name": "<REPO_NAME>",
      "branch": "main"
    },
    "production_settings": {
      "build_command": "npm run build",
      "deploy_command": "npx wrangler deploy",
      "build_token_uuid": "<BUILD_TOKEN_UUID>",
      "environment_variables": {
        "NODE_ENV": {"value": "production", "is_secret": false}
      }
    },
    "previews_enabled": true,
    "previews_base_config": {
      "build_command": "npm run build",
      "deploy_command": "npx wrangler preview",
      "build_token_uuid": "<BUILD_TOKEN_UUID>",
      "environment_variables": {
        "NODE_ENV": {"value": "development", "is_secret": false}
      }
    }
  }'
```

Get build settings, list builds, get build logs, and cancel a build:

```bash
curl -s "https://api.cloudflare.com/client/v4/accounts/{account_id}/builds/workers/{worker_tag}" \
  --header "Authorization: Bearer <API_TOKEN>"

curl -s "https://api.cloudflare.com/client/v4/accounts/{account_id}/builds/workers/{worker_tag}/builds" \
  --header "Authorization: Bearer <API_TOKEN>" \
  | jq '.result[] | {build_uuid, status, build_outcome, branch: .build_trigger_metadata.branch, created_on}'

curl -s "https://api.cloudflare.com/client/v4/accounts/{account_id}/builds/builds/{build_uuid}/logs" \
  --header "Authorization: Bearer <API_TOKEN>"

curl -s "https://api.cloudflare.com/client/v4/accounts/{account_id}/builds/builds/{build_uuid}/cancel" \
  --header "Authorization: Bearer <API_TOKEN>" \
  --request PUT
```

Update a Preview (PATCH) and build a Preview (POST):

```bash
curl -s "https://api.cloudflare.com/client/v4/accounts/{account_id}/builds/workers/{worker_tag}/previews/{preview_id}" \
  --header "Authorization: Bearer <API_TOKEN>" \
  --header "Content-Type: application/json" \
  --request PATCH \
  --data '{
    "auto_build": false,
    "settings": {
      "build_command": "npm run build:preview"
    }
  }'

curl -s "https://api.cloudflare.com/client/v4/accounts/{account_id}/builds/workers/{worker_tag}/previews/{preview_id}/builds" \
  --header "Authorization: Bearer <API_TOKEN>" \
  --header "Content-Type: application/json" \
  --request POST \
  --data '{"branch": "feature-branch"}'
```

## Options / Props

API token permissions (the Builds API requires requests to act on behalf of a Cloudflare user: use a **user-owned API token** created from **My Profile** > **API Tokens**; select _Account_ for each permission and include the account that owns your Worker. An account-owned API token does not represent a user, so the Builds API returns `Invalid token` even if it has the required account permissions):

| Permission | Access level | Why you need it |
| --- | --- | --- |
| Workers Builds Configuration | Edit | Manage build settings and Previews, and work with builds |
| Workers Scripts | Read | Needed to get your Worker tag and to list Worker deployments |

Top-level request fields:

| Field | Description |
| --- | --- |
| `git_repository` | The repository to connect. `branch` is your production branch. |
| `production_settings` | Build settings for pushes to your production branch |
| `previews_enabled` | Whether pushes to other branches create or update Previews |
| `previews_base_config` | Build settings copied to each new Preview. `deploy_command` is your Preview command. |

`production_settings` and `previews_base_config` fields:

| Field | Type | Description |
| --- | --- | --- |
| `build_command` | string | Command to build your project (for example, `npm run build`) |
| `deploy_command` | string | Command to deploy your Worker (for example, `npx wrangler deploy` or `npx wrangler preview`) |
| `build_token_uuid` | string | UUID of the build token used to deploy your Worker |
| `root_directory` | string | Path to your project, relative to the repository root. Defaults to `/`. |
| `path_includes` | array | File path patterns that start a build |
| `path_excludes` | array | File path patterns that do not start a build |
| `build_caching_enabled` | boolean | Whether builds reuse cached dependencies and build artifacts. Defaults to `true`. |
| `environment_variables` | object | Build-time variables. Set `is_secret` to `true` to mask a value in build logs. |

Preview fields (list Previews):

| Field | Description |
| --- | --- |
| `preview_id` | Identifier of the Preview |
| `branch` | Git branch the Preview tracks |
| `auto_build` | Whether pushes to the branch build this Preview. Manual builds and Deploy Hooks run regardless. |
| `auto_delete` | Whether deleting the Git branch also deletes this Preview |

## Notes

- Prerequisites: install the Cloudflare GitHub App once (**Settings** > **Builds** > **Connect** > **GitHub**); get GitHub user and repo IDs; get a `build_token_uuid` from **Settings** > **Builds** > **API token** or `GET /builds/tokens` (a build token is different from the API token).
- Updates (PATCH `/builds/workers/{worker_tag}`): send only changed fields; set an environment variable to `null` to delete it; `{"previews_enabled": false}` turns Previews off; changes to `previews_base_config` apply to Previews created afterward (add `?patch_existing_previews=true` for existing ones).
- Workers connected before Worker Previews use legacy branch builds, and `previews_base_config` updates those settings.
- `environment_variables` are build-time only.
- Start a production build without pushing: create a Deploy Hook for the production branch and POST to its URL. Builds older than 90 days are not returned; logs are retained 90 days.
- List Previews: `GET /builds/workers/{worker_tag}/previews` (jq filter `.result[] | {preview_id, branch, auto_build, auto_delete}`); single Preview at `/previews/{preview_id}`; list a Preview's builds with GET on `/previews/{preview_id}/builds`.
- The `GET /builds/workers/{worker_tag}` response includes plain build variable values but omits secret values. If you use these settings to connect another Worker, supply the secret values separately and meet the connection prerequisites (repository authorization and a valid build token UUID).
- `cf` CLI: update an existing Builds configuration with `cf builds workers edit <worker>` (first look up the Worker tag with `cf workers get my-worker | jq -er '.id'` and `cf builds workers get "$worker_tag"`). The flags below are checked against the published `cf` 1.0.0 `dist/_meta/commands.json` (for example `--production-settings-build-command`, `--production-settings-environment-variables`, `--previews-base-config-*`).

```sh
cf builds workers edit "$worker_tag" \
  --production-settings-build-command 'npm run build' \
  --production-settings-environment-variables '{"BUILD_FLAG":{"value":"production","is_secret":false}}'
```

- Find the commit for a deployed version: the latest successful build in List builds does not always match the version serving live traffic (after a rollback or during a gradual deployment). Read the active deployment's `version_id` and `percentage` values (`GET /accounts/{account_id}/workers/scripts/{script_name}/deployments`, `.result.deployments[0].versions`), then look up builds with `GET /accounts/{account_id}/builds/builds?version_ids={version_ids}` (up to 20 comma-separated version UUIDs; `.result.builds` is keyed by `version_id`). A live version with no build record (uploaded directly with Wrangler, or built past the 90-day Builds retention limit) is recorded as `commit unknown`; a missing build record does not mean a different commit is serving traffic.

```bash
LIVE_VERSIONS=$(curl -s "https://api.cloudflare.com/client/v4/accounts/{account_id}/workers/scripts/{script_name}/deployments" \
  --header "Authorization: Bearer <API_TOKEN>" \
  | jq '.result.deployments[0].versions')

VERSION_IDS=$(echo "$LIVE_VERSIONS" | jq -r '[.[].version_id] | join(",")')

BUILDS=$(curl -s "https://api.cloudflare.com/client/v4/accounts/{account_id}/builds/builds?version_ids=$VERSION_IDS" \
  --header "Authorization: Bearer <API_TOKEN>" \
  | jq '.result.builds')

jq -n --argjson versions "$LIVE_VERSIONS" --argjson builds "$BUILDS" '
  $versions[] | {
    version_id,
    percentage,
    build_uuid: ($builds[.version_id].build_uuid // null),
    commit_hash: ($builds[.version_id].build_trigger_metadata.commit_hash // "commit unknown")
  }'
```

- The same lookup with `cf`: `cf workers deployments list --worker <SCRIPT_NAME> | jq '.deployments[0].versions'` and `cf builds versions get --version-ids "$VERSION_IDS" | jq '.builds'` (`cf` unwraps the API `result` envelope on stdout; both commands and their flags exist in `cf` 1.0.0).
- Source: https://developers.cloudflare.com/workers/ci-cd/builds/api-reference/ (cloudflare-docs production `e254aca`, fetched 2026-12-10)

## Related

- [builds-deploy-hooks.md](./builds-deploy-hooks.md)
- [builds-configuration.md](./builds-configuration.md)
- [builds-troubleshoot.md](./builds-troubleshoot.md)
- [previews-configuration.md](./previews-configuration.md)
