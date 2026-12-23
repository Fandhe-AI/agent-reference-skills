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

Latest entries, December 3 - 17, 2026 (as written in the source, link targets removed):

### December 17, 2026

- **Breaking.** Create Ruleset and Update Ruleset return `InvalidArgument` (HTTP 400) for a new or changed `ref_name_pattern` rule whose `pattern` is longer than 256 characters or uses a construct Origin can't evaluate in bounded work, such as a flag like `(?i)`, a look-around, or a `[:name:]` class. They also reject a write that would give a repository's rulesets more than 32 `ref_name_pattern` rules together. Such patterns used to be accepted at up to 1,024 characters. A pattern a ruleset already stores is still accepted unchanged when you send it back. Migration: rewrite the pattern to the shape that `rules[].parameters.pattern` describes on Create Ruleset before you create or change the rule.

### December 14, 2026

- **Breaking.** For a repository mirrored from github.com that was created, attached, or restored on or after December 14, `mirror.sourceId` is the repository's GitHub node ID in GitHub's next format, which starts with `R_`, even when GitHub's REST API still returns the legacy `MDEw…` ID for that repository. This applies wherever a response or webhook payload carries `mirror`, such as Get Repo and List Repos. Migration: compare the numeric GitHub repository ID that both formats encode, or request next-format IDs from GitHub with the `X-Github-Next-Global-ID: 1` header, instead of comparing `sourceId` with a GitHub `node_id` as a string.
- **Deprecated.** On mirrors set up before December 14, legacy `mirror.sourceId` values (`MDEw…`) will be replaced with the `R_` form of the same ID in a future release.

### December 9, 2026

- **Breaking.** List Commit Files, List Comparison Files, and List Pull Request Files return an empty `patch` for a file whose patch is larger than 1 MiB. They used to return those patches. Migration: when a file's `patchTooLarge` is `true`, compute its diff from a Git HTTPS fetch instead of reading `patch`.
- **Added.** Batch Get Pull Requests returns the pull requests for up to 1,000 pull numbers and head branches of one repository in one request: `POST /v1/origin/repos/{ownerSlug}/{repoName}/pulls:batchGet`.
- **Added.** Refresh Pull Request records a pull request's current head and base branch tips as its newest version, so readers see a branch move that no push event reported: `POST /v1/origin/repos/{ownerSlug}/{repoName}/pulls/{pullNumber}/refresh`.
- **Added.** Restore Pull Request Branch re-creates a merged or closed pull request's head branch at the last commit the pull request recorded: `POST /v1/origin/repos/{ownerSlug}/{repoName}/pulls/{pullNumber}/restore_branch`.
- **Added.** Delete Installation uninstalls an app installation from its namespace, with a Grok Build user credential that holds `namespace:installations:write`: `DELETE /v1/origin/namespaces/{namespaceSlug}/installations/{installationId}`.
- **Added.** List User Repository Invites lists the repository collaboration invites awaiting the authenticated user: `GET /v1/origin/user/invites`.
- **Added.** List User External Repositories lists the repositories the authenticated user can access as an external collaborator: `GET /v1/origin/user/external-repos`.
- **Added.** List Commit Files, List Comparison Files, and List Pull Request Files take an optional `excludePatch` query parameter. When it's `true`, every file's `patch` is empty and line counts are still returned. Their file entries also include a new `patchTooLarge` boolean, `true` when the file's patch is larger than 1 MiB.
- **Changed.** Create Git Ref lets a caller who can bypass a push ruleset on `git push`, such as one of the ruleset's bypass actors whose `bypassMode` is `always`, create a branch the ruleset blocks. Such a create used to return `FailedPrecondition` (HTTP 400) for every caller.

### December 8, 2026

- **Changed.** Create Pull Request Review returns a service account's live approval of a version, and creates no review, when the account sends `approve` for that version again with an empty or identical `body`. Origin dismisses nothing and sends no event for that request. Such a repeat used to create a second approval that dismissed the first. A request that carries `comments`, or follows a new request for the account's review, still creates a review.

### December 5, 2026

- **Breaking.** The seven inbound IP allowlist endpoints under `/v1/origin/namespaces/{namespaceSlug}/inbound-ip-allowlist` were removed: Get Inbound IP Allowlist, Update Inbound IP Allowlist, Add Inbound IP Allowlist Entry, Get Inbound IP Allowlist Entry, Delete Inbound IP Allowlist Entry, Update Inbound IP Allowlist Entry, and Replace Inbound IP Allowlist Entries. Origin no longer keeps its own allowlist for each namespace: it enforces the IP allowlist your team or organization sets on the Grok Dashboard; see IP allowlist on Origin. Migration: manage allowed addresses in the IP allowlist on your team or organization's **Security** page, or programmatically through the Admin API, instead of calling the inbound IP allowlist endpoints.
- **Changed.** Admins of a team's organization belong to the team's `admins` and `members` team groups whether or not they're on the team, so they hold both groups' grants on the team's namespace and its repositories. Origin used to give them only the grants of their own role on the team.

### December 4, 2026

- **Added.** The `repository.transferred` webhook event is delivered when a repository moves to another owner namespace, to installations on the destination namespace. Its payload carries `repository` as it is after the move, `previousOwner`, `previousName`, `actor`, and `transferredAt`; see Repository Transferred. Subscribe in the app's settings or with the `events` field of Create App or Update App.
- **Changed.** Origin no longer sends deliveries to a webhook URL whose host is a loopback address, such as `localhost` or `127.0.0.1`. Each delivery fails on its first attempt with no request and no retries, where it used to run through all seven attempts. On List Webhook Deliveries, that attempt's `lastAttempt` has an `errorMessage`, no `responseStatusCode`, and a `latencyMs` of 0.

### December 3, 2026

- **Changed.** A line-anchored comment thread whose lines Origin has recorded as belonging to a commit outside its `version`'s diff, meaning neither that version's head nor the merge base its left side is read from, comes back in the file-level shape: `path` and `side` stay set, and `startLine` and `endLine` are `0`. Such a thread used to carry its recorded line range. Any other accepted line range comes back unchanged, including a line outside a diff hunk. This applies to `thread` on List Pull Request Comments, Get Pull Request Comment, Create Pull Request Comment, and Update Pull Request Comment, to Update Pull Request Thread, and to `pull_request.comment.created` payloads.
- **Changed.** A `serviceAccount` actor's `displayName` names Grok Build's Bugbot, Automations, and environment build accounts by product: `Bugbot`, `Automation`, and `Env Builds`. These accounts used to be named `Cursor`. The names apply wherever a response or webhook payload carries a `serviceAccount` actor, including `performedVia.serviceAccount`, such as `author.serviceAccount` on Get Pull Request and `actor.serviceAccount` on Get Check Run. Identify these accounts by `serviceAccount.type` or `serviceAccount.id`, not by `displayName`; see Resource references.
- **Changed.** The `pageToken` description on List Pull Request Files states that the token is bound to the head and base of the diff it pages, so a push to the pull request or a move of its base branch makes an earlier token fail with `InvalidArgument` (HTTP 400). That's how Origin already answered those requests. The description used to say the token was bound to the pull request version.

### November 18 - 25, 2026

Condensed from the source, not verbatim:

- November 25, 2026 - **Added.** List Pull Requests accepts an optional `authorPerformedVia` query parameter, an `app_…` or `sa_…` ID, that returns only pull requests a user opened through that app or service account, such as their personal Grok bot. A pull request the app or service account authored itself doesn't match; filter those with `author`.
- November 23, 2026 - **Breaking.** Create Pull Request Review rejects a bot service account's `approve` of a version that is no longer the pull request's latest with `FailedPrecondition` (HTTP 400), and records nothing. Migration: have the bot review the pull request's latest version and approve that version.
- November 22, 2026 - **Changed.** Get Blob states that a blob larger than 4 MiB (decoded) is rejected with `FailedPrecondition` (HTTP 400); fetch larger files by cloning over Git HTTPS. Get Git Ref states a pull request's merge preview ref is deleted when the pull request merges or closes, or the merge has conflicts, and that Prepare Pull Request Merge Ref refreshes it.
- November 19, 2026 - **Changed.** Create Git Ref returns `InvalidArgument` (HTTP 400) for a branch name longer than 4,000 bytes in UTF-8. Visible comments, submitted reviews, review requests, and label changes move a pull request's `updatedAt` forward. When Origin can't read a team's inbound IP allowlist, it keeps the last copy for up to ten minutes, then refuses with `PermissionDenied` (HTTP 403).
- November 18, 2026 - **Breaking.** Create/Update Ruleset reject a `push_repository` ruleset whose `includedRefNames` or `excludedRefNames` holds a pattern (migration: send empty lists, or use `push_branch` / `push_tag`), and reject lists whose brace groups and ranges expand to more than 1,024 patterns. **Added.** List Installation User Repositories (`GET /v1/origin/user/installations/{installationId}/repos`); Update Repo accepts `name` to rename (delivers `repository.renamed`).

## Notes

- The `Breaking` entries from October 2026 include: pull request auto-merge restrictions for service accounts (Oct 27), Get Repo Tarball returning `302` with an allowlist-bound download URL (Oct 22-23), `origin-cursor-managed-actor` replaced by named `serviceAccount` actors (Oct 9), user `email` empty without `repository:members:read` (Oct 6), `mirror` on Get Repo requiring `repository:mirror:read` (Oct 6), and split scopes `repository:members:read` / `repository:mirror:sync` / `repository:mirror:read` (Oct 3). Consult the official page for each entry's migration guidance.
- The December 3 - 17 entries are reproduced above with link targets removed; older entries are only summarized; the full changelog (566 lines in the retrieved source) is not reproduced. Entries from December 17 back to October 2, 2026 were read; older entries were not read for this skill.
- The OpenAPI specification (`/build/agents-window/api/origin/openapi.yaml`) is the authoritative source when updating an integration.
- Source: https://docs.grok.com/build/agents-window/api/origin/changelog (retrieved 2026-12-07; December 3 - 17 entries added 2026-12-23)

## Related

- [API overview](./api-overview.md)
- [Scopes](./api-scopes.md)
- [Webhooks](./api-webhooks.md)
