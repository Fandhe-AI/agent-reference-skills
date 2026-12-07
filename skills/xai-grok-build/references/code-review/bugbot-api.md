---
source: https://docs.grok.com/build/agents-window/bugbot
---

# Bugbot API

Enterprise teams can use the Bugbot API to trigger reviews and retrieve per-review analytics. Authenticate with Basic Authentication using an API key from Grok Dashboard → API Keys (https://grok.com/dashboard/api-keys).

## Signature / Usage

```bash
curl --request POST \
  --url https://api.cursor.com/bugbot/review \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "prUrl": "https://github.com/your-org/your-repo/pull/42"
  }'
```

Dry run:

```bash
curl --request POST \
  --url https://api.cursor.com/bugbot/review \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "prUrl": "https://github.com/your-org/your-repo/pull/42",
    "dryRun": true
  }'
```

Response:

```json
{
  "outcome": "success",
  "message": "Bugbot review queued",
  "request_id": "6e0d261c-86a2-4383-89f0-9162c1c10662",
  "dry_run": false
}
```

Error (`400 Bad Request`):

```json
{
  "outcome": "error",
  "message": "Bugbot is disabled for this repository"
}
```

Review analytics:

```bash
curl --get https://api.cursor.com/analytics/team/bugbot-reviews \
  -u YOUR_API_KEY: \
  --data-urlencode 'startDate=2026-06-01' \
  --data-urlencode 'endDate=2026-06-29' \
  --data-urlencode 'repo=github.com/your-org/your-repo' \
  --data-urlencode 'prNumber=42' \
  --data-urlencode 'page=1' \
  --data-urlencode 'pageSize=100'
```

```bash
curl --get https://api.cursor.com/analytics/team/bugbot-reviews \
  -u YOUR_API_KEY: \
  --data-urlencode 'dryRun=true' \
  --data-urlencode 'repo=github.com/your-org/your-repo' \
  --data-urlencode 'prNumber=42'
```

Response (posted review):

```json
{
  "data": [
    {
      "request_id": "6e0d261c-86a2-4383-89f0-9162c1c10662",
      "timestamp": "2026-06-29T19:42:18.000Z",
      "repo": "github.com/your-org/your-repo",
      "repo_node_id": "R_kgDOABCDEF",
      "pr_author": "octocat",
      "pr_number": 42,
      "commit_sha": "9f3c2a1b7d8e4f5061728394a5b6c7d8e9f0a1b2",
      "bugs_found": 2,
      "cost_cents": 42.5,
      "dry_run": false,
      "publication_status": "posted",
      "bugs": [
        {
          "comment_id": "2147483999",
          "resolution_status": "resolved",
          "severity": "high"
        },
        {
          "comment_id": "2147484000",
          "resolution_status": "unresolved",
          "severity": "medium"
        }
      ]
    }
  ],
  "pagination": {
    "page": 1,
    "pageSize": 100,
    "totalItems": 1,
    "totalPages": 1,
    "hasNextPage": false,
    "hasPreviousPage": false
  },
  "params": {
    "metric": "bugbot-reviews",
    "teamId": 12345,
    "startDate": "2026-06-01",
    "endDate": "2026-06-29",
    "repo": "github.com/your-org/your-repo",
    "prNumber": 42,
    "page": 1,
    "pageSize": 100
  }
}
```

Response (dry-run review):

```json
{
  "data": [
    {
      "request_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
      "timestamp": "2026-06-29T20:15:03.000Z",
      "repo": "github.com/your-org/your-repo",
      "repo_node_id": "R_kgDOABCDEF",
      "pr_author": "octocat",
      "pr_number": 42,
      "commit_sha": "9f3c2a1b7d8e4f5061728394a5b6c7d8e9f0a1b2",
      "bugs_found": 1,
      "cost_cents": null,
      "dry_run": true,
      "publication_status": "dry_run",
      "bugs": [
        {
          "comment_id": null,
          "resolution_status": null,
          "severity": "medium",
          "title": "Unbounded retry loop",
          "description": "retry() recurses without a ceiling.",
          "locations": [
            { "file": "src/net.ts", "start_line": 5, "end_line": 9 }
          ]
        }
      ]
    }
  ],
  "pagination": {
    "page": 1,
    "pageSize": 100,
    "totalItems": 1,
    "totalPages": 1,
    "hasNextPage": false,
    "hasPreviousPage": false
  },
  "params": {
    "metric": "bugbot-reviews",
    "teamId": 12345,
    "startDate": "2026-06-01",
    "endDate": "2026-06-29",
    "repo": "github.com/your-org/your-repo",
    "prNumber": 42,
    "dryRun": true,
    "page": 1,
    "pageSize": 100
  }
}
```

## Options / Props

### `POST /bugbot/review` request body

| Name | Type | Description |
| :--- | :--- | :---------- |
| `prUrl` | string (required) | Full GitHub pull request or GitLab merge request URL. |
| `dryRun` | boolean (optional) | When `true`, run analysis and persist findings without posting anything to the SCM provider. Default: `false`. |

### `GET /analytics/team/bugbot-reviews` query parameters

| Name | Type | Description |
| :--- | :--- | :---------- |
| `startDate` | string (optional) | Start of the analytics range. Defaults to 7 days ago. |
| `endDate` | string (optional) | End of the analytics range. Defaults to now. |
| `repo` | string (optional) | Repository filter in `host/owner/repo` form. Protocol and `.git` suffix are optional. |
| `prNumber` | number (optional) | Pull request or merge request number. |
| `page` | number (optional) | Page number for pagination. Default: `1`. |
| `pageSize` | number (optional) | Number of reviews per page. Default: `100`, max: `250`. |
| `dryRun` | boolean (optional) | Filter to dry-run (`true`) or posted (`false`) reviews only. |

## Notes

- `/bugbot/review` queues a review for a pull request or merge request; it returns when the review is queued and the review runs asynchronously. Requires an API key with `admin:*` scope. Limited to 30 requests per minute per team.
- With `dryRun` set to `true`, the full analysis pipeline runs without posting review comments, inline comments, checks, or other SCM side effects. Dry-run reviews still persist findings and are billed like normal reviews. Retrieve them with `GET /analytics/team/bugbot-reviews`. Dry-run requests have an additional limit of 10 requests per minute per team. A dry-run response uses `"message": "Bugbot dry-run review queued"` and `"dry_run": true`. Save `request_id` to match the completed review in the analytics endpoint.
- `/analytics/team/bugbot-reviews` returns one item per completed Bugbot review, including the pull request author, reviewed commit, findings count, billed cost, and per-finding resolution data. Includes posted and dry-run reviews. Requires an API key with `read:*` scope. Date formats follow the team analytics API Date Formats section.
- `pr_author` is the SCM username of the pull request author; use it with `cost_cents` to attribute Bugbot spend to authors. `repo_node_id`, `pr_author`, `pr_number`, `commit_sha`, `cost_cents`, `bugs[].comment_id`, `bugs[].resolution_status`, and `bugs[].severity` may be `null` when unavailable. `cost_cents` is `null` when the review is not billed separately. For dry-run reviews, `bugs[].title`, `bugs[].description`, and `bugs[].locations` carry the finding content; dry-run findings have `comment_id: null` and `resolution_status: null`.
- Workflow: (1) call `POST /bugbot/review` with the PR URL (optionally `"dryRun": true`); (2) save the returned `request_id`; (3) poll `GET /analytics/team/bugbot-reviews` filtering by `repo` and `prNumber` (use `dryRun=true` for dry-run reviews); (4) find the item whose `request_id` matches. Analytics may take a short time to become available after a review is queued.
- The Grok Build Bugbot API is unrelated to Claude Code or OpenAI Codex APIs.
- Source: https://docs.grok.com/build/agents-window/bugbot (retrieved 2026-12-07)

## Related

- [bugbot-admin-api.md](./bugbot-admin-api.md)
- [bugbot-overview.md](./bugbot-overview.md)
