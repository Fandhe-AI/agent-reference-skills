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
| Get rate limit | `/v1/origin/rate_limit` | Auth: App JWT, Installation token, Installation user token, Grok Build user credential |
| Get authenticated app | `/v1/origin/app` | Auth: App JWT |
| List app installations | `/v1/origin/app/installations` | Auth: App JWT |
| Get app installation | `/v1/origin/app/installations/` | Auth: App JWT |
| Delete app installation | `/v1/origin/app/installations/` | Auth: App JWT |
| Create installation access token | `/v1/origin/app/installations//access_tokens` | Auth: App JWT |
| Create installation user token | `/v1/origin/app/installations//user_access_tokens` | Installation scope: `namespace:user_tokens:write`. Auth: App JWT |
| List app installation repositories | `/v1/origin/installation/repos` | Auth: Installation token |
| List installation user repositories | `/v1/origin/user/installations//repos` | `repository:metadata:read`. Auth: Installation user token |
| List webhook deliveries | `/v1/origin/app/webhook/deliveries` | Auth: App JWT |
| Batch redeliver webhook deliveries | `/v1/origin/app/webhook/deliveries:batchRedeliver` | Auth: App JWT |
| Ping webhook | `/v1/origin/app/webhook/pings` | Auth: App JWT |
| Get app | `/v1/origin/apps/` | `namespace:apps:read`. Auth: Grok Build user credential |
| Update app | `/v1/origin/apps/` | `app:settings:write`. Auth: Grok Build user credential |
| Add app signing key | `/v1/origin/apps//signing_keys` | `app:settings:write`. Auth: Grok Build user credential |
| Revoke app signing key | `/v1/origin/apps//signing_keys/` | `app:settings:write`. Auth: Grok Build user credential |
| List namespace apps | `/v1/origin/namespaces//apps` | `namespace:apps:read`. Auth: Grok Build user credential |
| Create app | `/v1/origin/namespaces//apps` | `namespace:apps:create`. Auth: Grok Build user credential |
| Add app installation repositories | `/v1/origin/namespaces//installations//repos` | `namespace:installations:write`. Auth: Grok Build user credential |
| Delete installation | `/v1/origin/namespaces//installations/` | `namespace:installations:write`. Auth: Grok Build user credential |

### Repositories

| Operation | Path | Scope / Auth |
| --- | --- | --- |
| List namespaces | `/v1/origin/namespaces` | Auth: Grok Build user credential |
| List repos | `/v1/origin/repos/` | `namespace:repositories:read`. Auth: Grok Build user credential |
| Get repo | `/v1/origin/repos//` | `repository:metadata:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Update repo | `/v1/origin/repos//` | `repository:settings:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Create repo | `/v1/origin/repos/` | `namespace:repositories:create`. Auth: Installation token, Installation user token, Grok Build user credential |
| List branches | `/v1/origin/repos///branches` | `repository:contents:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Get repository collaborator permission | `/v1/origin/repos///collaborators//permission` | `repository:members:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| List user repository invites | `/v1/origin/user/invites` | Auth: Grok Build user credential |
| List user external repositories | `/v1/origin/user/external-repos` | Auth: Grok Build user credential |
| Get repo tarball | `/v1/origin/repos///tarball/` | `repository:contents:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Sync mirror | `/v1/origin/repos//:syncMirror` | `repository:mirror:sync`. Auth: Installation token, Installation user token, Grok Build user credential |

### Checks

| Operation | Path | Scope / Auth |
| --- | --- | --- |
| Post check run | `/v1/origin/repos///check-runs` | `repository:checks:write`. Auth: Installation token |
| Batch upsert check runs | `/v1/origin/repos///check-runs:batchUpsert` | `repository:checks:write`. Auth: Installation token |
| Get check run | `/v1/origin/repos///check-runs/` | `repository:checks:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| List check run annotations | `/v1/origin/repos///check-runs//annotations` | `repository:checks:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Create check run annotations | `/v1/origin/repos///check-runs//annotations` | `repository:checks:write`. Auth: Installation token |
| Rerequest check run | `/v1/origin/repos///check-runs//rerequest` | `repository:contents:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Get check suite | `/v1/origin/repos///check-suites/` | `repository:checks:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| List check runs for suite | `/v1/origin/repos///check-suites//check-runs` | `repository:checks:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| List check runs for commit | `/v1/origin/repos///commits//check-runs` | `repository:checks:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| List check suites for commit | `/v1/origin/repos///commits//check-suites` | `repository:checks:read`. Auth: Installation token, Installation user token, Grok Build user credential |

### Commits and contents

| Operation | Path | Scope / Auth |
| --- | --- | --- |
| List commits | `/v1/origin/repos///commits` | `repository:contents:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Get commit | `/v1/origin/repos///commits/` | `repository:contents:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| List commit files | `/v1/origin/repos///commits//files` | `repository:contents:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Compare commits | `/v1/origin/repos///compare/` | `repository:contents:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| List comparison files | `/v1/origin/repos///compare//files` | `repository:contents:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Get contents | `/v1/origin/repos///contents` | `repository:contents:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Batch get contents | `/v1/origin/repos///contents:batchGet` | `repository:contents:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Grep contents | `/v1/origin/repos//:grep` | `repository:contents:read`. Auth: Installation token, Installation user token, Grok Build user credential |

### Git data

| Operation | Path | Scope / Auth |
| --- | --- | --- |
| Get blob | `/v1/origin/repos///git/blobs/` | `repository:contents:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Get Git commit | `/v1/origin/repos///git/commits/` | `repository:contents:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Create commit from files | `/v1/origin/repos///git/commits:createFromFiles` | `repository:contents:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Get Git ref | `/v1/origin/repos///git/ref/` | `repository:contents:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Create Git ref | `/v1/origin/repos///git/refs` | `repository:contents:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Delete Git ref | `/v1/origin/repos///git/refs/` | `repository:contents:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| List matching Git refs | `/v1/origin/repos///git/matching-refs` | `repository:contents:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| List matching Git refs by path | `/v1/origin/repos///git/matching-refs/` | `repository:contents:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Get tag | `/v1/origin/repos///git/tags/` | `repository:contents:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Get tree | `/v1/origin/repos///git/trees/` | `repository:contents:read`. Auth: Installation token, Installation user token, Grok Build user credential |

### Grants

| Operation | Path | Scope / Auth |
| --- | --- | --- |
| List repository grants | `/v1/origin/repos///grants` | `repository:settings:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Upsert repository grant | `/v1/origin/repos///grants` | `repository:settings:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Delete repository grant | `/v1/origin/repos///grants` | `repository:settings:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| List namespace grants | `/v1/origin/namespaces//grants` | `namespace:settings:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Upsert namespace grant | `/v1/origin/namespaces//grants` | `namespace:settings:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Delete namespace grant | `/v1/origin/namespaces//grants` | `namespace:settings:write`. Auth: Installation token, Installation user token, Grok Build user credential |

### Labels

| Operation | Path | Scope / Auth |
| --- | --- | --- |
| List labels | `/v1/origin/repos///labels` | `repository:labels:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Create label | `/v1/origin/repos///labels` | `repository:labels:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Get label | `/v1/origin/repos///labels/` | `repository:labels:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Delete label | `/v1/origin/repos///labels/` | `repository:labels:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Update label | `/v1/origin/repos///labels/` | `repository:labels:write`. Auth: Installation token, Installation user token, Grok Build user credential |

### Pull requests

| Operation | Path | Scope / Auth |
| --- | --- | --- |
| List pull requests | `/v1/origin/repos///pulls` | `repository:pull_requests:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Get pull request | `/v1/origin/repos///pulls/` | `repository:pull_requests:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Batch get pull requests | `/v1/origin/repos///pulls:batchGet` | `repository:pull_requests:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Create pull request | `/v1/origin/repos///pulls` | `repository:pull_requests:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Update pull request | `/v1/origin/repos///pulls/` | `repository:pull_requests:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Refresh pull request | `/v1/origin/repos///pulls//refresh` | `repository:pull_requests:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Enable pull request auto merge | `/v1/origin/repos///pulls//auto_merge` | `repository:contents:write`. Auth: Installation token, Grok Build user credential |
| Disable pull request auto merge | `/v1/origin/repos///pulls//auto_merge` | `repository:pull_requests:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Restore pull request branch | `/v1/origin/repos///pulls//restore_branch` | `repository:contents:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| List pull request comments | `/v1/origin/repos///pulls//comments` | `repository:pull_requests:reviews:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Get pull request comment | `/v1/origin/repos///pulls/comments/` | `repository:pull_requests:reviews:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Delete pull request comment | `/v1/origin/repos///pulls/comments/` | `repository:pull_requests:reviews:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Create pull request comment | `/v1/origin/repos///pulls//comments` | `repository:pull_requests:reviews:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Update pull request comment | `/v1/origin/repos///pulls/comments/` | `repository:pull_requests:reviews:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Add pull request comment reaction | `/v1/origin/repos///pulls/comments//reactions` | `repository:pull_requests:reviews:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Remove pull request comment reaction | `/v1/origin/repos///pulls/comments//reactions/` | `repository:pull_requests:reviews:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Update pull request thread | `/v1/origin/repos///pulls/threads/` | `repository:pull_requests:reviews:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| List pull request commits | `/v1/origin/repos///pulls//commits` | `repository:pull_requests:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| List pull request files | `/v1/origin/repos///pulls//files` | `repository:pull_requests:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| List pull request labels | `/v1/origin/repos///pulls//labels` | `repository:pull_requests:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Set pull request labels | `/v1/origin/repos///pulls//labels` | `repository:pull_requests:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Add pull request labels | `/v1/origin/repos///pulls//labels` | `repository:pull_requests:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Remove all pull request labels | `/v1/origin/repos///pulls//labels` | `repository:pull_requests:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Remove pull request label | `/v1/origin/repos///pulls//labels/` | `repository:pull_requests:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Merge pull request | `/v1/origin/repos///pulls//merge` | `repository:contents:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Prepare pull request merge ref | `/v1/origin/repos///pulls//merge_ref` | `repository:pull_requests:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Get pull request mergeability | `/v1/origin/repos///pulls//mergeability` | `repository:pull_requests:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| List pull request requested reviewers | `/v1/origin/repos///pulls//requested_reviewers` | `repository:pull_requests:reviews:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Request pull request reviewers | `/v1/origin/repos///pulls//requested_reviewers` | `repository:pull_requests:reviews:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Remove pull request requested reviewers | `/v1/origin/repos///pulls//requested_reviewers` | `repository:pull_requests:reviews:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| List pull request reviews | `/v1/origin/repos///pulls//reviews` | `repository:pull_requests:reviews:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Create pull request review | `/v1/origin/repos///pulls//reviews` | `repository:pull_requests:reviews:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Update pull request review | `/v1/origin/repos///pulls//reviews/` | `repository:pull_requests:reviews:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Dismiss pull request review | `/v1/origin/repos///pulls//reviews//dismissals` | `repository:pull_requests:reviews:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Search pull requests | `/v1/origin/search/pulls` | `repository:pull_requests:read`, `repository:pull_requests:reviews:read`. Auth: Grok Build user credential |

### Rulesets

| Operation | Path | Scope / Auth |
| --- | --- | --- |
| List rulesets | `/v1/origin/repos///rulesets` | `repository:rulesets:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Create ruleset | `/v1/origin/repos///rulesets` | `repository:rulesets:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Get ruleset | `/v1/origin/repos///rulesets/` | `repository:rulesets:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Update ruleset | `/v1/origin/repos///rulesets/` | `repository:rulesets:write`. Auth: Installation token, Installation user token, Grok Build user credential |
| Delete ruleset | `/v1/origin/repos///rulesets/` | `repository:rulesets:write`. Auth: Installation token, Installation user token, Grok Build user credential |

### SSH certificate authorities

| Operation | Path | Scope / Auth |
| --- | --- | --- |
| List SSH certificate authorities | `/v1/origin/namespaces//ssh-certificate-authorities` | `namespace:settings:read`. Auth: Installation token, Installation user token, Grok Build user credential |
| Add SSH certificate authority | `/v1/origin/namespaces//ssh-certificate-authorities` | `namespace:settings:write`. Auth: Grok Build user credential |
| Delete SSH certificate authority | `/v1/origin/namespaces//ssh-certificate-authorities/` | `namespace:settings:write`. Auth: Grok Build user credential |
| Set SSH certificate requirement | `/v1/origin/namespaces//ssh-certificate-authorities:setRequirement` | `namespace:settings:write`. Auth: Grok Build user credential |

## Notes

- The per-operation request and response field tables are not reproduced; read them on the official page or in the OpenAPI specification. The table lists operation names, paths, scopes and credential kinds as each operation's section states them; `-` means the section states none.
- Every operation carries a unique `operationId`; where one operation answers two URL shapes, the second shape's id takes a `_2` suffix, as in `OriginService_GetRepoTarball_2`.
- Recent breaking changes (per the [changelog](./api-changelog.md)): since December 9, 2026, List Commit Files, List Comparison Files and List Pull Request Files can return an empty `patch`; for mirrors of github.com created, attached or restored on or after December 14, `mirror.sourceId` is the `R_` form of the GitHub node ID; since December 17, Create Ruleset and Update Ruleset reject some new or changed `ref_name_pattern` patterns, including ones longer than 256 characters. The seven inbound IP allowlist endpoints were removed on December 5.
- Source: https://docs.grok.com/build/agents-window/api/origin (retrieved 2026-12-23)

## Related

- [Origin API overview](./api-overview.md)
- [Origin API scopes](./api-scopes.md)
- [Origin Grants API](./api-grants.md)
- [Origin Migrations API](./api-migrations.md)
