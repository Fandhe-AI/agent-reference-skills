---
source: https://developers.cloudflare.com/pages/platform/known-issues/
---

# Known issues

Documented bugs and limitations for Pages builds, Git configuration, custom domains and Functions, plus cleanup scripts.

## Signature / Usage

Delete one deployment with the Cloudflare CLI (`cf`; `--force` skips the prompt and `--allow-aliased` allows deletion of deployments with aliases):

```sh
cf pages deployments delete <DEPLOYMENT_ID> --project-name <PROJECT_NAME>
```

Delete all deployments of a project except the active production deployment, in batches. This is destructive and permanently deletes deployments, including potential rollback targets: run it only against the intended project, pause automatic deployments, and avoid manual deployments or rollbacks while it runs. Bash (needs `jq`):

```bash
#!/usr/bin/env bash
set -euo pipefail

project="${1:?usage: $0 <project-name> [parallelism]}"
parallel="${2:-5}"

project_data=$(cf pages get "$project")
prod_id=$(jq -r '.canonical_deployment.id | strings' <<<"$project_data")
if [ -z "$prod_id" ]; then
    echo "Cannot identify the active production deployment for '$project'. Nothing was deleted." >&2
    exit 1
fi

echo "Production: $prod_id"
deleted=0

while :; do
    deployments=$(cf pages deployments list \
        --project-name "$project" --page 1 --per-page 25)

    to_delete=$(jq -r --arg keep "$prod_id" '.[] | select(.id != $keep) | .id' <<<"$deployments")
    if [ -z "$to_delete" ]; then
        break
    fi

    count=$(printf '%s\n' "$to_delete" | wc -l | tr -d ' ')
    echo "Deleting batch of $count deployments..."

    failed=$(printf '%s\n' "$to_delete" | xargs -P "$parallel" -I{} \
        sh -c 'cf pages deployments delete "$1" --project-name "$2" --force --allow-aliased >/dev/null \
               || echo "$1"' _ {} "$project")

    if [ -n "$failed" ]; then
        echo "The following deployments failed to delete:" >&2
        printf '%s\n' "$failed" >&2
        exit 1
    fi

    deleted=$((deleted + count))
done

if [ "$deleted" -eq 0 ]; then
    echo "Nothing to delete. Production: $prod_id"
else
    echo "Done. Deleted $deleted deployments. Kept production: $prod_id"
fi
```

PowerShell 7+:

```powershell
param(
    [Parameter(Mandatory=$true)][string]$ProjectName,
    [int]$Throttle = 5
)

$ErrorActionPreference = "Stop"

$projectJson = cf pages get $ProjectName
if ($LASTEXITCODE -ne 0) {
    throw "Failed to retrieve the Pages project '$ProjectName'."
}

$prodId = ($projectJson | ConvertFrom-Json).canonical_deployment.id
if ($prodId -isnot [string] -or [string]::IsNullOrWhiteSpace($prodId)) {
    throw "Cannot identify the active production deployment for '$ProjectName'. Nothing was deleted."
}

Write-Output "Production: $prodId"
$deleted = 0

while ($true) {
    $deploymentsJson = cf pages deployments list `
        --project-name $ProjectName --page 1 --per-page 25
    if ($LASTEXITCODE -ne 0) {
        throw "Failed to list deployments for '$ProjectName'."
    }

    $deployments = $deploymentsJson | ConvertFrom-Json
    $toDelete = @($deployments | Where-Object { $_.id -ne $prodId })
    if ($toDelete.Count -eq 0) {
        break
    }

    Write-Output "Deleting batch of $($toDelete.Count) deployments..."

    $results = @($toDelete | ForEach-Object -Parallel {
        $id = $_.id
        $output = cf pages deployments delete $id `
            --project-name $using:ProjectName --force --allow-aliased 2>&1
        if ($LASTEXITCODE -ne 0) {
            [pscustomobject]@{ Id = $id; Output = $output -join "`n" }
        }
    } -ThrottleLimit $Throttle)

    if ($results.Count -gt 0) {
        foreach ($failure in $results) {
            [Console]::Error.WriteLine("Failed to delete $($failure.Id): $($failure.Output)")
        }
        exit 1
    }

    $deleted += $toDelete.Count
}

if ($deleted -eq 0) {
    Write-Output "Nothing to delete. Production: $prodId"
} else {
    Write-Output "Done. Deleted $deleted deployments. Kept production: $prodId"
}
```

Send a descriptive `User-Agent` header from an automated client (Python example):

```python
import urllib.request

req = urllib.request.Request(
    "https://example.com/data.json",
    headers={"User-Agent": "my-app/1.0 (+https://example.com)"},
)
urllib.request.urlopen(req)
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `projectName` / `$1` | string | — | Project to clean (first argument). |
| `parallelism` / `-Throttle` | integer | 5 | Number of concurrent deletions (second argument in Bash). |

## Notes

- Cloudflare's Pages landing page says "Start new projects with Workers" (Workers + static assets supports most Pages use cases); see the cloudflare-workers skill (static-assets/migrate-from-pages).
- Builds and deployment: only GitHub and GitLab support automatic CI/CD builds (use Direct Upload for other platforms); incremental builds are not supported; uploading a `/functions` directory through dashboard Direct Upload does not work; commits and pull requests from forked repositories do not create a preview deployment.
- Git configuration: a Git-integrated project cannot switch to Direct Upload; disable or pause automatic deployments, or delete the project and create one pointing at another repository.
- Build configuration: `*.pages.dev` subdomains cannot be changed (delete and recreate). The page no longer lists fixed default versions: default language and tool versions depend on the project's build image version, and you pin Node.js, Hugo or another tool with an environment variable or version file (see the build image page, "Override default versions"). Netlify Forms are not supported; Pages Functions are the equivalent of Netlify Serverless Functions.
- Custom domains: not possible to add a wildcard domain (`*.domain.com`), a domain that already has a Worker routed on it, or a domain with a Cloudflare Access policy already enabled. Cloudflare Load Balancer does not work with `*.pages.dev` projects (`Error 1000: DNS points to prohibited IP`); to use a Pages project as an origin, select **Add host header** when creating the pool and set both the host header value and the endpoint address to your `pages.dev` domain. Validation needs `http://{domain_name}/.well-known/acme-challenge/*` reachable. Advanced Certificates cannot be used with Pages.
- Browser Integrity Check (BIC): all requests to a Pages project, on `*.pages.dev` or a custom domain, are evaluated by BIC on the Cloudflare-managed `pages.dev` zone, and you cannot turn it off for a Pages project. Turning off BIC in your own zone, or adding a custom rule or configuration rule that skips it, only affects your zone. Clients sending some default library `User-Agent` headers (for example the default Python `urllib` user agent) receive HTTP `403` with error 1010. Recommended fix: send a descriptive `User-Agent` identifying your application (it need not be a browser user agent; see the Python snippet above). If you need full control over BIC and your domain's nameservers are managed by Cloudflare, serve the site with Workers static assets on a Custom Domain or route in your zone (see the cloudflare-workers skill, static-assets/migrate-from-pages).
- Source: https://developers.cloudflare.com/pages/platform/known-issues/ (fetched 2026-12-10, cloudflare-docs 9849621)
- Pages Functions: adding or removing polyfills is not supported (bundlers such as webpack may fail); `passThroughOnException()` is unavailable for advanced mode (`_worker.js`) and is less resilient than in Workers (Pages wraps the code in try...catch and falls back to `env.ASSETS.fetch()`, so CPU time or memory failures can still throw).
- Access on `*.pages.dev`: after **Settings** > **Enable access policy**, use **Manage** on the preview policy, open **Access** > **Applications**, **Configure**, and delete the wildcard `*` in **Subdomain** under **Public hostname** (rename the application if needed). Then re-enable the access policy; two policies result (`*.pages.dev` and `*.<YOUR_SITE>.pages.dev`). If the project has a custom domain, also create a self-hosted Access application for it (**Zero Trust** > **Access controls** > **Applications**), otherwise custom domain visitors see an Access login that does not work.
- A project with over 100 deployments may not be deletable; delete deployments individually with the Cloudflare CLI (`cf`, see the Cloudflare CLI get-started page: https://developers.cloudflare.com/cf/get-started/) until 100 or fewer remain, then delete the project. The scripts above keep the active production deployment (including one restored by a rollback), stop before deleting anything if they cannot identify it, and stop after the current batch if a deletion fails. The bash script needs `jq`; the PowerShell script uses `ForEach-Object -Parallel` (PowerShell 7+). The latest deployment for a branch cannot be deleted, so the scripts may report such deployments as failed.
- Source inconsistency: the official page now deletes deployments with the separate Cloudflare CLI (`cf pages deployments delete`, `--force` and `--allow-aliased`) rather than Wrangler. Measured with wrangler 4.172.1: `wrangler pages deployment delete <deployment-id>` exists with `--project-name` and `-f`/`--force` ("Delete even if the deployment has an active alias") and no `--allow-aliased`; `wrangler pages deployment list` has `--project-name`, `--environment` and `--json` but no `--page` / `--per-page`. The `cf` commands in the scripts above are verbatim from the official page and were not run here.

## Related

- [Limits](./limits.md)
- [Preview deployments](../configuration/preview-deployments.md)
- [Custom domains](../configuration/custom-domains.md)
- [Build image](../configuration/build-image.md)
