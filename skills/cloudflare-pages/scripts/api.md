---
source: https://developers.cloudflare.com/pages/configuration/api/, https://developers.cloudflare.com/pages/configuration/branch-build-controls/, https://developers.cloudflare.com/pages/configuration/deploy-hooks/
---

# Pages REST API

Copy-paste `curl` commands for the Pages REST API. Export credentials once in the shell instead of typing them inline; never commit them.

## Signature / Usage

### Set credentials

Adapted (not in the official docs): the token is read from a silent prompt so it is not typed into a command line or shell history.

Run this in Bash or Zsh: `read -s` is not POSIX `sh` (it fails in dash, for example `/bin/sh` on Ubuntu). In a POSIX shell use `stty -echo; read CLOUDFLARE_API_TOKEN; stty echo` instead of the `read` line.

```bash
export ACCOUNT_ID="<ACCOUNT_ID>"
export PROJECT_NAME="<PROJECT_NAME>"
read -rs CLOUDFLARE_API_TOKEN && export CLOUDFLARE_API_TOKEN  # paste the token, then press Enter
```

### List projects

`page` must be at least `1` and `per_page` accepts integers from `1` to `10`; a `per_page` greater than `10` returns HTTP `400` (error `8000024`). Adapted (not in the official docs): the official page shows this request as an `APIRequest` component only, so the shell form below is composed from its path, method and parameters.

```bash
curl "https://api.cloudflare.com/client/v4/accounts/${ACCOUNT_ID}/pages/projects?page=2&per_page=10" \
	--request GET \
	--header "Authorization: Bearer ${CLOUDFLARE_API_TOKEN}"
```

### List deployments of a project

```bash
curl "https://api.cloudflare.com/client/v4/accounts/${ACCOUNT_ID}/pages/projects/${PROJECT_NAME}/deployments" \
	--request GET \
	--header "Authorization: Bearer ${CLOUDFLARE_API_TOKEN}"
```

### Update the production branch (Direct Upload projects)

```bash
curl --request PATCH \
  "https://api.cloudflare.com/client/v4/accounts/${ACCOUNT_ID}/pages/projects/${PROJECT_NAME}" \
  --header "Authorization: Bearer ${CLOUDFLARE_API_TOKEN}" \
  --header "Content-Type: application/json" \
  --data '{"production_branch": "main"}'
```

Adapted from the official docs: placeholders replaced by quoted environment variables.

### Trigger a build with a deploy hook

Deploy hooks are created in the dashboard under the Pages project **Settings** > **Build** > **Add deploy hook**; the dashboard shows the unique URL and a ready-made POST snippet to copy. The source does not give a command line for it, so copy that snippet from the dashboard.

> **Warning**: A deploy hook URL needs no further authentication. Treat it like an application secret, do not commit it, and delete and regenerate it if you suspect unauthorized use.

## Notes

- The API token needs the Cloudflare Pages permission (`Pages Read` for reads, `Pages Write` for changes). Create it under Account API tokens as a custom token (**Create Custom Token** > **Get started**) with the Cloudflare Pages permission set to Edit (or Read for read-only requests); the page no longer mentions the Edit Cloudflare Workers template.
- Export credentials once in the shell and never commit them.

- Pages automatically deletes deployments older than 30 days (except the 100 most recent and the current production deployment), per the Limits page; the official cron examples that delete old preview deployments call the delete endpoint with `?force=true` and skip production deployments.
- Source: https://developers.cloudflare.com/pages/configuration/api/ (fetched 2026-12-10, cloudflare-docs 9849621)

## Related

- [Pages REST API](../references/configuration/api.md)
- [Deploy hooks](../references/configuration/deploy-hooks.md)
- [Branch build controls](../references/configuration/branch-build-controls.md)
- Full endpoint and object reference: https://developers.cloudflare.com/api/resources/pages/subresources/projects/methods/list/
