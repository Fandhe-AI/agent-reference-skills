---
source: https://docs.grok.com/build/agents-window/api/origin
---

# Origin API: Endpoint Index

Index of Origin API operations with the path shown on the official page, the required scope and the accepted credential kinds.

## Signature / Usage

```text
GET /v1/origin/repos/_/REPO_ID
```

## Options / Props

Path parameters are elided in the retrieved Markdown twin of the official page (for example `/v1/origin/repos///pulls//merge`); consult the OpenAPI specification (https://docs.grok.com/build/agents-window/api/origin/openapi.yaml) for parameter names and HTTP methods. Credential kinds: `app` (app JWT), `installation`, `installation_as_user`, `user` (Grok Build user credential). "IT / IUT / User" below abbreviates "Installation token, Installation user token, Grok Build user credential".

### Apps and installations

| Operation | Path | Scope / Auth |
| --- | --- | --- |
| Get rate limit | `/v1/origin/rate_limit` | App JWT, Installation token, Installation user token, Grok Build user credential |
| Get authenticated app | `/v1/origin/app` | App JWT |
| List app installations | `/v1/origin/app/installations` | App JWT |
| Get app installation | `/v1/origin/app/installations/` | App JWT |
| Delete app installation | `/v1/origin/app/installations/` | App JWT |
| Create installation access token | `/v1/origin/app/installations//access_tokens` | App JWT |
| Create installation user token | `/v1/origin/app/installations//user_access_tokens` | `namespace:user_tokens:write` |
| List app installation repositories | `/v1/origin/installation/repos` | Installation token |
| List installation user repositories | `/v1/origin/user/installations//repos` | `repository:metadata:read`; Installation user token |
| List webhook deliveries | `/v1/origin/app/webhook/deliveries` | App JWT |
| Batch redeliver webhook deliveries | `/v1/origin/app/webhook/deliveries:batchRedeliver` | App JWT |
| Ping webhook | `/v1/origin/app/webhook/pings` | App JWT |
| Get app | `/v1/origin/apps/` | `namespace:apps:read`; User |
| Update app | `/v1/origin/apps/` | `app:settings:write`; User |
| Add app signing key | `/v1/origin/apps//signing_keys` | `app:settings:write`; User |
| Revoke app signing key | `/v1/origin/apps//signing_keys/` | `app:settings:write`; User |
| List namespace apps | `/v1/origin/namespaces//apps` | `namespace:apps:read`; User |
| Create app | `/v1/origin/namespaces//apps` | `namespace:apps:create`; User |
| Add app installation repositories | `/v1/origin/namespaces//installations//repos` | `namespace:installations:write`; User |

### Repositories

| Operation | Path | Scope / Auth |
| --- | --- | --- |
| List namespaces | `/v1/origin/namespaces` | — |
| List repos | `/v1/origin/repos/` | `namespace:repositories:read`; User |
| Get repo | `/v1/origin/repos//` | `repository:metadata:read`; IT / IUT / User |
| Delete repo | `/v1/origin/repos//` | `namespace:repositories:delete`; User |
| Update repo | `/v1/origin/repos//` | `repository:settings:write`; IT / IUT / User |
| Create repo | `/v1/origin/repos/` | `namespace:repositories:create`; IT / IUT / User |
| List branches | `/v1/origin/repos///branches` | `repository:contents:read`; IT / IUT / User |
| Get repository collaborator permission | `/v1/origin/repos///collaborators//permission` | `repository:members:read`; IT / IUT / User |
| Get repo tarball | `/v1/origin/repos///tarball/` | `repository:contents:read`; IT / IUT / User |
| Sync mirror | `/v1/origin/repos//:syncMirror` | `repository:mirror:sync`; IT / IUT / User |
| Detach repo mirror, Get mirror transition job, Get active mirror transition job, Transition repo mirror | documented on the migrations page | see the migrations page in this category |

### Checks

| Operation | Path | Scope / Auth |
| --- | --- | --- |
| Post check run | `/v1/origin/repos///check-runs` | `repository:checks:write`; Installation token |
| Batch upsert check runs | `/v1/origin/repos///check-runs:batchUpsert` | `repository:checks:write`; Installation token |
| Get check run | `/v1/origin/repos///check-runs/` | `repository:checks:read`; IT / IUT / User |
| List check run annotations | `/v1/origin/repos///check-runs//annotations` | `repository:checks:read`; IT / IUT / User |
| Create check run annotations | `/v1/origin/repos///check-runs//annotations` | `repository:checks:write`; Installation token |
| Rerequest check run | `/v1/origin/repos///check-runs//rerequest` | `repository:contents:write`; IT / IUT / User |
| Get check suite | `/v1/origin/repos///check-suites/` | `repository:checks:read`; IT / IUT / User |
| List check runs for suite | `/v1/origin/repos///check-suites//check-runs` | `repository:checks:read`; IT / IUT / User |
| List check runs for commit | `/v1/origin/repos///commits//check-runs` | `repository:checks:read`; IT / IUT / User |
| List check suites for commit | `/v1/origin/repos///commits//check-suites` | `repository:checks:read`; IT / IUT / User |

### Commits and contents

| Operation | Path | Scope (all `repository:contents:read`; IT / IUT / User) |
| --- | --- | --- |
| List commits | `/v1/origin/repos///commits` | `repository:contents:read` |
| Get commit | `/v1/origin/repos///commits/` | `repository:contents:read` |
| List commit files | `/v1/origin/repos///commits//files` | `repository:contents:read` |
| Compare commits | `/v1/origin/repos///compare/` | `repository:contents:read` |
| List comparison files | `/v1/origin/repos///compare//files` | `repository:contents:read` |
| Get contents | `/v1/origin/repos///contents` | `repository:contents:read` |
| Batch get contents | `/v1/origin/repos///contents:batchGet` | `repository:contents:read` |
| Grep contents | `/v1/origin/repos//:grep` | `repository:contents:read` |

### Git data

| Operation | Path | Scope |
| --- | --- | --- |
| Get blob | `/v1/origin/repos///git/blobs/` | `repository:contents:read` |
| Get Git commit | `/v1/origin/repos///git/commits/` | `repository:contents:read` |
| Create commit from files | `/v1/origin/repos///git/commits:createFromFiles` | `repository:contents:write` |
| Get Git ref | `/v1/origin/repos///git/ref/` | `repository:contents:read` |
| Create Git ref | `/v1/origin/repos///git/refs` | `repository:contents:write` |
| Delete Git ref | `/v1/origin/repos///git/refs/` | `repository:contents:write` |
| List matching Git refs | `/v1/origin/repos///git/matching-refs` | `repository:contents:read` |
| List matching Git refs by path | `/v1/origin/repos///git/matching-refs/` | `repository:contents:read` |
| Get tag | `/v1/origin/repos///git/tags/` | `repository:contents:read` |
| Get tree | `/v1/origin/repos///git/trees/` | `repository:contents:read` |

### Grants and inbound IP allowlist

| Operation | Path | Scope / Auth |
| --- | --- | --- |
| List / Upsert / Delete repository grants | `/v1/origin/repos///grants` | `repository:settings:read` (list) / `repository:settings:write` (upsert, delete); IT / IUT / User |
| List / Upsert / Delete namespace grants | `/v1/origin/namespaces//grants` | `namespace:settings:read` (list) / `namespace:settings:write` (upsert, delete); IT / IUT / User |
| Get inbound IP allowlist | `/v1/origin/namespaces//inbound-ip-allowlist` | `namespace:settings:read`; IT / IUT / User |
| Update inbound IP allowlist | `/v1/origin/namespaces//inbound-ip-allowlist` | `namespace:settings:write`; User |
| Add inbound IP allowlist entry | `/v1/origin/namespaces//inbound-ip-allowlist/entries` | `namespace:settings:write`; User |
| Get inbound IP allowlist entry | `/v1/origin/namespaces//inbound-ip-allowlist/entries/` | `namespace:settings:read`; IT / IUT / User |
| Delete / Update inbound IP allowlist entry | `/v1/origin/namespaces//inbound-ip-allowlist/entries/` | `namespace:settings:write`; User |
| Replace inbound IP allowlist entries | `/v1/origin/namespaces//inbound-ip-allowlist/entries:replace` | `namespace:settings:write`; User |

### Labels

| Operation | Path | Scope (IT / IUT / User) |
| --- | --- | --- |
| List labels | `/v1/origin/repos///labels` | `repository:labels:read` |
| Create label | `/v1/origin/repos///labels` | `repository:labels:write` |
| Get label | `/v1/origin/repos///labels/` | `repository:labels:read` |
| Delete / Update label | `/v1/origin/repos///labels/` | `repository:labels:write` |

### Pull requests

| Operation | Path | Scope |
| --- | --- | --- |
| List pull requests | `/v1/origin/repos///pulls` | `repository:pull_requests:read` |
| Get pull request | `/v1/origin/repos///pulls/` | `repository:pull_requests:read` |
| Create pull request | `/v1/origin/repos///pulls` | `repository:pull_requests:write` |
| Update pull request | `/v1/origin/repos///pulls/` | `repository:pull_requests:write` |
| Enable pull request auto merge | `/v1/origin/repos///pulls//auto_merge` | `repository:contents:write`; Installation token, User |
| Disable pull request auto merge | `/v1/origin/repos///pulls//auto_merge` | `repository:pull_requests:write` |
| List pull request comments | `/v1/origin/repos///pulls//comments` | `repository:pull_requests:reviews:read` |
| Get pull request comment | `/v1/origin/repos///pulls/comments/` | `repository:pull_requests:reviews:read` |
| Create pull request comment | `/v1/origin/repos///pulls//comments` | `repository:pull_requests:reviews:write` |
| Update / Delete pull request comment | `/v1/origin/repos///pulls/comments/` | `repository:pull_requests:reviews:write` |
| Add pull request comment reaction | `/v1/origin/repos///pulls/comments//reactions` | `repository:pull_requests:reviews:write` |
| Remove pull request comment reaction | `/v1/origin/repos///pulls/comments//reactions/` | `repository:pull_requests:reviews:write` |
| Update pull request thread | `/v1/origin/repos///pulls/threads/` | `repository:pull_requests:reviews:write` |
| List pull request commits | `/v1/origin/repos///pulls//commits` | `repository:pull_requests:read` |
| List pull request files | `/v1/origin/repos///pulls//files` | `repository:pull_requests:read` |
| List pull request labels | `/v1/origin/repos///pulls//labels` | `repository:pull_requests:read` |
| Set / Add / Remove all pull request labels | `/v1/origin/repos///pulls//labels` | `repository:pull_requests:write` |
| Remove pull request label | `/v1/origin/repos///pulls//labels/` | `repository:pull_requests:write` |
| Merge pull request | `/v1/origin/repos///pulls//merge` | `repository:contents:write` |
| Prepare pull request merge ref | `/v1/origin/repos///pulls//merge_ref` | `repository:pull_requests:read` |
| Get pull request mergeability | `/v1/origin/repos///pulls//mergeability` | `repository:pull_requests:read` |
| List pull request requested reviewers | `/v1/origin/repos///pulls//requested_reviewers` | `repository:pull_requests:reviews:read` |
| Request / Remove pull request reviewers | `/v1/origin/repos///pulls//requested_reviewers` | `repository:pull_requests:reviews:write` |
| List pull request reviews | `/v1/origin/repos///pulls//reviews` | `repository:pull_requests:reviews:read` |
| Create pull request review | `/v1/origin/repos///pulls//reviews` | `repository:pull_requests:reviews:write` |
| Update pull request review | `/v1/origin/repos///pulls//reviews/` | `repository:pull_requests:reviews:write` |
| Dismiss pull request review | `/v1/origin/repos///pulls//reviews//dismissals` | `repository:pull_requests:reviews:write` |
| Search pull requests | `/v1/origin/search/pulls` | `repository:pull_requests:read`, `repository:pull_requests:reviews:read`; Grok Build user credential only |

### Rulesets and SSH certificate authorities

| Operation | Path | Scope |
| --- | --- | --- |
| List / Get rulesets | `/v1/origin/repos///rulesets` (and `/rulesets/`) | `repository:rulesets:read` |
| Create ruleset | `/v1/origin/repos///rulesets` | `repository:rulesets:write` |
| Update / Delete ruleset | `/v1/origin/repos///rulesets/` | `repository:rulesets:write` |
| List SSH certificate authorities | `/v1/origin/namespaces//ssh-certificate-authorities` | `namespace:settings:read` |
| Add SSH certificate authority | `/v1/origin/namespaces//ssh-certificate-authorities` | `namespace:settings:write` |
| Delete SSH certificate authority | `/v1/origin/namespaces//ssh-certificate-authorities/` | `namespace:settings:write` |
| Set SSH certificate requirement | `/v1/origin/namespaces//ssh-certificate-authorities:setRequirement` | `namespace:settings:write` |

## Notes

- Not in this table: endpoints added on December 9, 2026 (Batch Get Pull Requests, Refresh Pull Request, Restore Pull Request Branch, Delete Installation, List User Repository Invites, List User External Repositories). See the [changelog](./api-changelog.md) for their paths.
- Removed on December 5, 2026 (per the [changelog](./api-changelog.md); this page was retrieved earlier and its table is not otherwise updated): the seven inbound IP allowlist endpoints under `/v1/origin/namespaces/{namespaceSlug}/inbound-ip-allowlist` listed under "Grants and inbound IP allowlist". Manage allowed addresses on your team or organization's **Security** page on the Grok Dashboard, or through the Admin API, instead.
- The per-operation request and response field tables (about 13,000 lines on the official page) are not reproduced; they are generated from the OpenAPI specification. This index records only the operation names, paths, scopes and credential kinds shown on the official page. The scope and credential for Update ruleset / Delete ruleset and the SSH certificate authority rows follow the scope table on the official page; verify against the OpenAPI `x-origin-scopes` extension before relying on them.
- Every operation carries a unique `operationId`; where one operation answers two URL shapes, the second shape's id takes a `_2` suffix, as in `OriginService_GetRepoTarball_2`.
- Source: https://docs.grok.com/build/agents-window/api/origin (retrieved 2026-12-07)

## Related

- [Origin API overview](./api-overview.md)
- [Origin API scopes](./api-scopes.md)
- [Origin Grants API](./api-grants.md)
- [Origin Migrations API](./api-migrations.md)
