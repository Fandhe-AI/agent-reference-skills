# Issue Artifacts API

Endpoints to create, read, update and delete artifacts (plans, links, HTML and other content) attached to an issue.

公式ドキュメント: https://docs.github.com/en/rest/issues/artifacts

## Signature / Usage

| Method | Path | Description |
|---|---|---|
| GET | `/repos/{owner}/{repo}/issues/{issue_number}/artifacts` | List artifacts, ordered by artifact number |
| POST | `/repos/{owner}/{repo}/issues/{issue_number}/artifacts` | Create an artifact |
| GET | `/repos/{owner}/{repo}/issues/{issue_number}/artifacts/{artifact_number}` | Get an artifact with its version history |
| PATCH | `/repos/{owner}/{repo}/issues/{issue_number}/artifacts/{artifact_number}` | Update the name, body, or both |
| DELETE | `/repos/{owner}/{repo}/issues/{issue_number}/artifacts/{artifact_number}` | Permanently delete an artifact |

Send `X-GitHub-Api-Version: 2026-03-10` (the official curl examples omit this header).

```curl
curl -L \
  -X POST \
  https://api.github.com/repos/OWNER/REPO/issues/ISSUE_NUMBER/artifacts \
  -d '{
  "type": "generic",
  "name": "Research notes",
  "body": "## Findings\n\nThe API supports issue artifacts."
}'
```

## Options / Props

| Name | Type | Description |
|---|---|---|
| `type` | string | `generic` (default), `link`, `plan`, `embedded_html`. Also a query filter on the list endpoint |
| `name` | string | Required on create. Human-readable name |
| `body` | string | Required on create. Content; HTML source for `embedded_html` |
| `per_page` / `page` | integer | Pagination (default 30, max 100 on the list endpoint) |

## Notes

- The list and get endpoints work without authentication for public repositories. The list response is a bare array with no `Link` header or total count
- Creating, updating and deleting require permission to update the issue. `403` can occur for read-only or locked repositories, or a GitHub App with only `issues: read`
- Writes can be throttled with `429`; retry after the indicated delay. `410` is returned when the resource is gone
- Available for GitHub Free, Team and Enterprise Cloud on GitHub.com. GitHub Enterprise Server support is planned for 3.25, and data residency for early 2027
- Source: https://docs.github.com/en/rest/issues/artifacts (Article Body API, fetched 2026-12-24)
- Source: https://github.blog/changelog/2026-12-10-issue-artifacts-ga/ (fetched 2026-12-24)

## Related

- [issues.md](./issues.md)
- [comments.md](./comments.md)
