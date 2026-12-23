---
source: https://docs.grok.com/build/agents-window/api/origin
---

# Origin API conventions

Pagination, errors, IDs, repository paths, and resource references shared by all endpoints.

## Signature / Usage

Error body (Google RPC-style):

```json
{
  "code": 5,
  "message": "resource not found",
  "details": []
}
```

Repository by stable ID (send `_` as the owner slug and the ID as the repository name):

```text
GET /v1/origin/repos/_/REPO_ID
```

## Options / Props

| Item | Convention |
| --- | --- |
| `pageSize` | Defaults to 30, capped at 100. Send the same `pageSize` on every request in a sequence. |
| `pageToken` | Opaque token from the preceding page. Do not inspect or construct it. Restart when filters change. Invalid or mismatched non-empty tokens return `400`. |
| `nextPageToken` | Empty when no next page exists. No total counts. |

## Notes

- Common HTTP statuses: `400`, `401`, `403`, `404`, `429`, `500`, `503`; some Git-database operations return `409`. Branch on HTTP status and `code`; `message` is developer-facing text.
- A `404` never distinguishes a nonexistent resource from one your app cannot reach. A `403` can also mean a team's inbound IP allowlist refused the request's address.
- `details` carries typed entries: `google.rpc.BadRequest` field violations, and a `google.rpc.RequestInfo` entry on every error. Every error response carries the request ID in the `X-Request-ID` header and in `RequestInfo`; quote it when contacting Grok Build.
- IDs are opaque type-prefixed strings (`app_…`, `i_…`); don't parse them. A repository keeps its ID across a rename.
- Repository paths `{ownerSlug}/{repoName}` resolve case-insensitively; read canonical casing from Get Repo. The ID form survives a rename and grants nothing on its own; a malformed ID returns `400`; Create Repo rejects `_`.
- Resource references: `RepositoryReference`, `PullRequestReference`, `ThreadReference`, and `OriginActor` (exactly one of `user`, `app`, `serviceAccount`; a `user` can carry `performedVia`). In pull request, review, comment, check run, requested reviewer, and merge eligibility responses, a `user` actor's `email` is an empty string unless the caller holds `repository:members:read` on the repository; every other response and webhook payload that carries a user includes it. An actor field is absent when the user or service account has been deleted. Ignore unknown fields when decoding reviewers.
- Source: https://docs.grok.com/build/agents-window/api/origin (retrieved 2026-12-07)

## Related

- [API overview](./api-overview.md)
- [Rate limits](./api-rate-limits.md)
- [Scopes](./api-scopes.md)
