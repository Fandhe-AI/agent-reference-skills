---
source: https://docs.grok.com/build/agents-window/api/origin
---

# Origin API scopes

Request only the minimum scopes your app needs. `repository:metadata:read` and app or installation metadata access are granted automatically.

## Signature / Usage

Scopes are requested through the `scope` parameter of the installation URL:

```text
https://cursor.com/codebase/apps/install
  ?client_id=APP_ID
  &scope=SPACE_SEPARATED_SCOPES
```

## Options / Props

| Scope | Allows |
| --- | --- |
| `repository:metadata:read` | Read repository metadata. Added automatically. |
| `repository:members:read` | Read a collaborator's permission on a repository. See user email addresses in pull request, review, comment, check run, requested reviewer, and merge eligibility responses. Filter pull requests by author email. |
| `repository:contents:read` | Read commits, branches, contents, comparison files, and low-level Git objects. Search file text. Download a repository archive. Clone, fetch, and pull over Git HTTPS. |
| `repository:contents:write` | Push over Git HTTPS. Merge pull requests and turn on their auto-merge. Create branches and commit file changes through the Git data endpoints. Re-request a check run. Dismiss another reviewer's `request_changes` review, together with `repository:pull_requests:reviews:write`. |
| `repository:pull_requests:read` | Read pull requests, changed files, pull request commits, assigned labels, and merge eligibility. Refresh a pull request's test merge against the current tip of its base branch. |
| `repository:pull_requests:write` | Create and update pull requests. Assign and remove pull request labels. Turn off a pull request's auto-merge. |
| `repository:pull_requests:reviews:read` | Read pull request comments, comment threads, submitted reviews, and requested reviewers. |
| `repository:pull_requests:reviews:write` | Create and update comments; add and remove comment reactions; resolve and reopen comment threads; create, update, and dismiss reviews; request and remove reviewers. |
| `repository:checks:read` | Read check suites, runs, and check run annotations. |
| `repository:checks:write` | Create and update check suites and runs. Append check run annotations. |
| `repository:labels:read` | Read the label definitions a repository owns. |
| `repository:labels:write` | Create, update, and delete repository label definitions. Together with `repository:pull_requests:write`, create the missing labels a pull request is assigned with `createMissing`. |
| `repository:rulesets:read` | Read repository rulesets. |
| `repository:rulesets:write` | Create, update, and delete repository rulesets. |
| `repository:settings:read` | Read the grants held directly on a repository. |
| `repository:settings:write` | Update repository settings: the default branch, visibility, merge methods, and automatic head-branch deletion. Upsert and delete grants on a repository. |
| `repository:mirror:read` | Read a repository's mirror source and direction from `mirror` on Get Repo. |
| `repository:mirror:sync` | Sync a mirrored repository from its upstream source. |
| `namespace:settings:read` | Read the grants held directly on an owner. Read the SSH certificate authorities an owner trusts and whether it requires certificates. Read a namespace's inbound IP allowlist and its entries. |
| `namespace:settings:write` | Upsert and delete grants on an owner. Add and remove SSH certificate authorities and set whether the owner requires certificates. Add, update, remove, and replace inbound IP allowlist entries and set whether the namespace enforces its allowlist. The certificate authority and allowlist writes are carried by a Grok Build user credential. |
| `namespace:user_tokens:write` | Mint installation user tokens that act as a member of the installation's namespace. A token can't carry this scope. |
| `namespace:repositories:create` | Create repositories in the installation's namespace with Create Repo. Only an installation with the `all` repository-selection mode can use it. |

## Notes

- Changed on December 5, 2026 (per the [changelog](./api-changelog.md)): admins of a team's organization belong to the team's `admins` and `members` team groups whether or not they're on the team, so they hold both groups' grants on the team's namespace and its repositories.
- The inbound IP allowlist endpoints named in the `namespace:settings:read` / `namespace:settings:write` rows were removed on December 5, 2026 (per the [changelog](./api-changelog.md); this page was retrieved earlier and the rows are not updated).
- Requesting a `:write` scope also grants the matching `:read` scope; the reverse does not hold. An installation token can only narrow grants.
- Mirrored repositories: only `repository:metadata:read`, `repository:members:read`, `repository:contents:read`, `repository:mirror:read`, and `repository:mirror:sync` apply; every other scope returns `403` there. Over REST, reads, comparison, and Sync Mirror work; pull requests, reviews, comments, checks, rulesets, and writes are rejected. Over Git HTTPS, clone/fetch/pull/LFS download work; push and LFS upload are rejected. Treat the `403` as authoritative rather than deciding from `mirror.status`.
- Mirror-state changes: Transition Repo Mirror and Detach Repo Mirror take `repository:mirror:write` / `repository:mirror:delete`, which an app cannot request (user credential only; caller must also administer the upstream GitHub source).
- Not app-requestable: `namespace:installations:write` (Add App Installation Repositories); `namespace:apps:create` (Create App), `namespace:apps:read` (List Namespace Apps, Get App), `app:settings:write` (Update App, Add/Revoke App Signing Key) — carried by a Grok Build user credential.
- To look up a single operation's scope, read its `x-origin-scopes` extension in the OpenAPI spec; `ambient: true` means presenting the right credential is enough.
- Source: https://docs.grok.com/build/agents-window/api/origin (retrieved 2026-12-07)

## Related

- [Installation](./api-installation.md)
- [Authentication](./api-authentication.md)
- [Migration API](./api-migrations.md)
