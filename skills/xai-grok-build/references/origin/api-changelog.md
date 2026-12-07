---
source: https://docs.grok.com/build/agents-window/api/origin/changelog
---

# Origin API changelog

Changes to the Origin public API (endpoints, schemas, scopes, webhooks), grouped by day with the newest first. Each change carries one label: Breaking, Deprecated, Added, Changed, or Removed. Breaking and deprecated changes include migration guidance inline.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/api/origin

```text
https://api.cursor.com/v1/origin
```

Latest entries (condensed from the source, not verbatim):

- November 25, 2026 - **Added.** List Pull Requests accepts an optional `authorPerformedVia` query parameter, an `app_…` or `sa_…` ID, that returns only pull requests a user opened through that app or service account, such as their personal Grok bot. A pull request the app or service account authored itself doesn't match; filter those with `author`.
- November 23, 2026 - **Breaking.** Create Pull Request Review rejects a bot service account's `approve` of a version that is no longer the pull request's latest with `FailedPrecondition` (HTTP 400), and records nothing. Migration: have the bot review the pull request's latest version and approve that version.
- November 22, 2026 - **Changed.** Get Blob states that a blob larger than 4 MiB (decoded) is rejected with `FailedPrecondition` (HTTP 400); fetch larger files by cloning over Git HTTPS. Get Git Ref states a pull request's merge preview ref is deleted when the pull request merges or closes, or the merge has conflicts, and that Prepare Pull Request Merge Ref refreshes it.
- November 19, 2026 - **Changed.** Create Git Ref returns `InvalidArgument` (HTTP 400) for a branch name longer than 4,000 bytes in UTF-8. Visible comments, submitted reviews, review requests, and label changes move a pull request's `updatedAt` forward. When Origin can't read a team's inbound IP allowlist, it keeps the last copy for up to ten minutes, then refuses with `PermissionDenied` (HTTP 403).
- November 18, 2026 - **Breaking.** Create/Update Ruleset reject a `push_repository` ruleset whose `includedRefNames` or `excludedRefNames` holds a pattern (migration: send empty lists, or use `push_branch` / `push_tag`), and reject lists whose brace groups and ranges expand to more than 1,024 patterns. **Added.** List Installation User Repositories (`GET /v1/origin/user/installations/{installationId}/repos`); Update Repo accepts `name` to rename (delivers `repository.renamed`).

## Notes

- The `Breaking` entries from October 2026 include: pull request auto-merge restrictions for service accounts (Oct 27), Get Repo Tarball returning `302` with an allowlist-bound download URL (Oct 22-23), `origin-cursor-managed-actor` replaced by named `serviceAccount` actors (Oct 9), user `email` empty without `repository:members:read` (Oct 6), `mirror` on Get Repo requiring `repository:mirror:read` (Oct 6), and split scopes `repository:members:read` / `repository:mirror:sync` / `repository:mirror:read` (Oct 3). Consult the official page for each entry's migration guidance.
- Only the newest entries are summarized; the full changelog (566 lines in the retrieved source) is not reproduced. Entries from November 25 back to October 2, 2026 were read; older entries were not read for this skill.
- The OpenAPI specification (`/build/agents-window/api/origin/openapi.yaml`) is the authoritative source when updating an integration.
- Source: https://docs.grok.com/build/agents-window/api/origin/changelog (retrieved 2026-12-07)

## Related

- [API overview](./api-overview.md)
- [Scopes](./api-scopes.md)
- [Webhooks](./api-webhooks.md)
