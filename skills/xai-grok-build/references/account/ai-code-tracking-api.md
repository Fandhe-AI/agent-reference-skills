---
source: https://docs.grok.com/build/agents-window/account/teams/ai-code-tracking-api
---

# AI Code Tracking API

Tracks AI-generated code contributions across your team's repositories: per-commit AI usage and granular accepted AI changes. Uses Basic Authentication with your API key as the username, like the Admin API. Enterprise only; status Alpha (response shapes and fields may change). Metrics are calculated only for the git repository at the top level of the workspace root (multi-root workspaces are not supported).

## Signature / Usage

```bash
curl -X GET "https://api.cursor.com/analytics/ai-code/commits?startDate=7d&endDate=now&page=1&pageSize=100" \
  -u YOUR_API_KEY:
```

Response:

```json
{
  "items": [
    {
      "commitHash": "a1b2c3d4",
      "userId": "user_3k9x8q...",
      "userEmail": "developer@company.com",
      "repoName": "company/repo",
      "branchName": "main",
      "isPrimaryBranch": true,
      "commitSource": "ide",
      "totalLinesAdded": 120,
      "totalLinesDeleted": 30,
      "tabLinesAdded": 50,
      "tabLinesDeleted": 10,
      "composerLinesAdded": 40,
      "composerLinesDeleted": 5,
      "nonAiLinesAdded": 30,
      "nonAiLinesDeleted": 15,
      "message": "Refactor: extract analytics client",
      "commitTs": "2025-07-30T14:12:03.000Z",
      "createdAt": "2025-07-30T14:12:30.000Z"
    }
  ],
  "totalCount": 42,
  "page": 1,
  "pageSize": 100
}
```

Download CSV:

```bash
curl -L "https://api.cursor.com/analytics/ai-code/commits.csv?startDate=2025-07-01T00:00:00Z&endDate=now&user=user_3k9x8q..." \
  -u YOUR_API_KEY: \
  -o commits.csv
```

Changes:

```bash
curl -X GET "https://api.cursor.com/analytics/ai-code/changes?startDate=14d&endDate=now&page=1&pageSize=200" \
  -u YOUR_API_KEY:
```

```bash
curl -L "https://api.cursor.com/analytics/ai-code/changes.csv?startDate=30d&endDate=now" \
  -u YOUR_API_KEY: \
  -o changes.csv
```

Commit details (limited alpha; one hash or a comma-separated list):

```bash
curl -X GET "https://api.cursor.com/analytics/ai-code/commits/0aabf603dc906e05bf5e4d9fd423fdd517f2e43f?branch=main" \
  -u YOUR_API_KEY:
```

```bash
curl -X GET "https://api.cursor.com/analytics/ai-code/commits/abc123,def456,ghi789" \
  -u YOUR_API_KEY:
```

## Options / Props

### Endpoints

| Method | Path | Description |
| --- | --- | --- |
| GET | `/analytics/ai-code/commits` | Per-commit metrics attributing lines to TAB, COMPOSER, and non-AI (JSON, paginated) |
| GET | `/analytics/ai-code/commits.csv` | Same data as streaming CSV |
| GET | `/analytics/ai-code/changes` | Granular accepted AI changes grouped by deterministic `changeId` (JSON, paginated) |
| GET | `/analytics/ai-code/changes.csv` | Same data as streaming CSV |
| GET | `/analytics/ai-code/commits/:commitHash` | Commit details with blame annotations and referenced conversations (limited alpha) |

### Common query parameters

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `startDate` | string \| date | No | ISO date string, the literal "now", or relative days like "7d". Default: now - 7 days |
| `endDate` | string \| date | No | ISO date string, "now", or relative days like "0d". Default: now |
| `page` | number | No | Page number (1-based). Default: 1 (JSON endpoints) |
| `pageSize` | number | No | Results per page. Default: 100, Max: 1000 (JSON endpoints) |
| `user` | string | No | Filter by one user: email, encoded ID (`user_abc123...`), or numeric ID |
| `branch` | string | No | Commit details only: filter by branch name |

### Commit response fields

| Field | Type | Description |
| --- | --- | --- |
| `commitHash` | string | Git commit hash |
| `userId` | string | Encoded user ID |
| `userEmail` | string | User's email address |
| `repoName` | string \| null | Repository name |
| `branchName` | string \| null | Branch name |
| `isPrimaryBranch` | boolean \| null | Whether this is the primary branch |
| `commitSource` | "ide" \| "cli" \| "cloud" | Where the commit originated |
| `totalLinesAdded` / `totalLinesDeleted` | number | Total lines in commit |
| `tabLinesAdded` / `tabLinesDeleted` | number | Via TAB completions |
| `composerLinesAdded` / `composerLinesDeleted` | number | Via Composer |
| `nonAiLinesAdded` / `nonAiLinesDeleted` | number \| null | Non-AI lines |
| `message` | string \| null | Commit message |
| `commitTs` | string \| null | Commit timestamp (ISO) |
| `createdAt` | string | Ingestion timestamp (ISO) |

CSV columns use snake_case (`commit_hash`, `user_id`, `user_email`, `repo_name`, `branch_name`, `is_primary_branch`, `commit_source`, `total_lines_added`, ..., `commit_ts`, `created_at`).

### Change response fields

| Field | Type | Description |
| --- | --- | --- |
| `changeId` | string | Deterministic ID for the change |
| `userId` | string | Encoded user ID |
| `userEmail` | string | User's email address |
| `source` | "TAB" \| "COMPOSER" | Source of the AI change |
| `model` | string \| null | AI model used |
| `totalLinesAdded` / `totalLinesDeleted` | number | Lines added and deleted |
| `createdAt` | string | Ingestion timestamp (ISO) |
| `metadata` | Array | File metadata (`fileName`, `fileExtension`, `linesAdded`, `linesDeleted`); `fileName` may be omitted in privacy mode |

CSV columns: `change_id`, `user_id`, `user_email`, `source`, `model`, `total_lines_added`, `total_lines_deleted`, `created_at`, `metadata_json`.

### Commit details response

Returns `commits` (each with `commitHash`, `commitSource`, and `rangeAnnotations[]` holding `filePath` and `groups[]` of `conversationId`, `model`, `operationType`, and `ranges[]` of `start` / `end`) and `conversations` (`id`, `title`, `tldr`, `overview`, `summaryBullets`). The format is consistent even for a single commit.

## Notes

- Sources: TAB is accepted inline completions; COMPOSER is accepted diffs from Agent edits. `nonAiLinesAdded` and `nonAiLinesDeleted` are derived as max(0, totalLines - AI lines). `isPrimaryBranch` is true when the branch equals the repo's default branch and may be undefined if repo info is unavailable. Some fields may be absent in privacy mode.
- userId is an encoded external ID with the prefix `user_` and is stable for API consumption.
- Prefer the CSV endpoints for large extractions (they stream in pages of 10,000 records server-side). `commitTs` is the commit timestamp (unchanged if amended); `createdAt` is ingestion time on Grok Build's servers. Commit hashes aren't unique or unchangeable (an amended commit may appear twice).
- Access: Enterprise only (contact sales); the commit details endpoint is in limited alpha.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/teams/ai-code-tracking-api (retrieved 2026-12-07)

## Related

- [Usage analytics](./analytics.md)
- [Analytics API](./analytics-api.md)
- [Team Admin API](./admin-api.md)
