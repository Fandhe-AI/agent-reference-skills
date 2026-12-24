---
source: https://developers.cloudflare.com/pages/configuration/branch-build-controls/
---

# Branch deployment controls

Control which production and preview branches trigger automatic deployments in a Git-connected Pages project.

## Signature / Usage

Dashboard path: Pages project > **Settings** > **Builds & deployments** > **Configure Production deployments**. For a Direct Upload project there are no production branch controls; call the Update Project endpoint instead:

```bash
curl --request PATCH \
"https://api.cloudflare.com/client/v4/accounts/{account_id}/pages/projects/{project_name}" \
--header "Authorization: Bearer <API_TOKEN>" \
--header "Content-Type: application/json" \
--data "{\"production_branch\": \"main\"}"
```

Example: deploy only `release/` branches as previews. Adapted (not in the official docs): the official Example 3 lists these settings as bullets; they are re-rendered here as a text block (excludes evaluate before includes, so `*` in excludes would skip every branch).

```txt
Include Preview branches: release/*
Exclude Preview branches: (empty)
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| Production branch | branch name | first branch you push | Branch used for the production environment. |
| Enable automatic production branch deployments | checkbox | — | Turns automatic production deployments on or off; settings must be saved. |
| All non-Production branches | preview option | default | Every commit to a preview branch is deployed. |
| None | preview option | — | Turns off automatic builds for all preview branches. |
| Custom branches | preview option | — | Include and exclude lists of static branch names or wildcard rules. |
| Wildcard `*` | syntax | — | Matches zero or more characters; allowed alone or at the start or end of a rule (for example `fix/*`). |

## Notes

- Cloudflare's Pages landing page says "For new static sites and full-stack applications, start with Cloudflare Workers" (Workers supports static assets, framework guides and Git-connected builds); see the cloudflare-workers skill (static-assets/migrate-from-pages). Branch Deploy Controls are listed there as Pages-only.
- Evaluation order inside **Custom branches** (step 4 of the skip evaluation below): (1) Excludes, (2) Includes, (3) Skip. A branch matching neither is skipped.
- Source examples: include `fix/*`, `feat/*`, `chore/*` with an empty exclude list; include `*` and exclude `dependabot/*` to avoid dependabot deployments.
- The PATCH example uses placeholders in the URL and header; supply a real token through your shell or secret store rather than committing it.
- Adapted from the official docs: Example 3 (release-prefixed branches) is re-rendered from a bullet list as a text block.
- Source: https://developers.cloudflare.com/pages/configuration/branch-build-controls/ (fetched 2026-12-23, cloudflare-docs 41582ade5)

### Build skip behavior and evaluation order

Pages never skips retries or non-push triggers, such as manual deployments and [Deploy Hooks](./deploy-hooks.md).

When you push to a connected Git repository, Pages evaluates skip rules in this order and records the matching `skip_reason` on the deployment in the API:

1. Production deployments turned off (`production_deployments_disabled`): skips pushes to the production branch when automatic production deployments are turned off.
2. Commit message skip directives (`commit_message`): skips commits whose message contains a [skip directive](./github-integration.md) such as `[CI Skip]` or `[CF-Pages-Skip]`.
3. [Build watch paths](./build-watch-paths.md) (`path_config`): skips pushes when changed files do not match your build watch paths. Pages ignores path matching and builds anyway when a push has zero file changes, 3,000 or more file changes, or 20 or more commits.
4. Preview branch rules (`preview_deployments_disabled`, `branch_config`): skips non-production pushes when preview deployments are set to **None**, or when **Custom branches** rules exclude the branch or do not include it.

When multiple builds are queued for the same project, branch and environment (`production` or `preview`), Pages skips older queued builds and runs only the latest one. The API records these with `skip_reason` set to `superseded_queued_build`. This is expected behavior, not a build failure.

## Related

- [Git integration](./git-integration.md)
- [Preview deployments](./preview-deployments.md)
- [Rollbacks](./rollbacks.md)
