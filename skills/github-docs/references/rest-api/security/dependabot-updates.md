# Dependabot Updates API

Endpoints to trigger Dependabot version updates and to check the status of a version update job.

公式ドキュメント: https://docs.github.com/en/rest/dependabot/updates

## Signature / Usage

| Method | Path | Description |
|---|---|---|
| POST | `/repos/{owner}/{repo}/dependabot/updates` | Start a version update for one `dependabot.yml` entry |
| POST | `/repos/{owner}/{repo}/dependabot/updates/multi-ecosystem-groups/{group_name}` | Start version updates for every member of a multi-ecosystem group |
| GET | `/repos/{owner}/{repo}/dependabot/updates/{update_job_id}` | Get a version update job |

Send `X-GitHub-Api-Version: 2026-03-10` (the official curl examples omit this header).

```curl
curl -L \
  -X POST \
  https://api.github.com/repos/OWNER/REPO/dependabot/updates \
  -d '{
  "package_ecosystem": "npm",
  "directory": "/"
}'
```

## Options / Props

| Name | Type | Description |
|---|---|---|
| `package_ecosystem` | string (required) | The entry's `package-ecosystem` in `dependabot.yml` |
| `directory` | string (required) | A directory the entry covers, through `directory` or `directories`. `/` for the repository root |
| `target_branch` | string | The entry's `target-branch`. Defaults to the default branch |

| Status (POST, single entry) | Meaning |
|---|---|
| `200` | A job that has finished was returned instead of starting a new one |
| `201` | A new job was started |
| `202` | A job that is still queued or running was returned instead of starting a new one |

| Status (POST, multi-ecosystem group) | Meaning |
|---|---|
| `200` | Jobs that have all finished were returned instead of starting new ones |
| `201` | A new job was started |
| `202` | Jobs that are not all finished were returned instead of starting new ones |

Other statuses include `401`, `403`, `404`, `422` (validation failed or spammed), `429` and `503`.

Job response fields: `job_id`, `update_config_id`, `status` (`queued` / `in_progress` / `completed` / `completed_with_errors` / `failed` / `cancelled`), `finished_at`, `trigger` (`api` / `schedule` / `button` / `config_change` / `unknown`), `package_ecosystem`, `directories`, `target_branch`, `multi_ecosystem_group`, `pull_requests`, `errors`, `html_url`.

## Notes

- If an entry's latest job is unfinished or started in the last minute, that job is returned instead of starting a new one. Do not treat every successful response as a new run
- Requests are rate limited per account and per repository
- Entries that belong to a multi-ecosystem group cannot be updated on their own
- OAuth app tokens and classic PATs need `repo` (`public_repo` for public repositories). Getting a job requires write access to the repository
- Source: https://docs.github.com/en/rest/dependabot/updates (Article Body API, fetched 2026-12-24)
- Source: https://github.blog/changelog/2026-12-15-trigger-version-updates-from-the-dependabot-api-ga/ (fetched 2026-12-24)

## Related

- [dependabot-alerts.md](./dependabot-alerts.md)
- [dependabot-secrets.md](./dependabot-secrets.md)
