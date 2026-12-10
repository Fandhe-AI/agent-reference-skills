---
source: https://developers.cloudflare.com/pages/configuration/rollbacks/
---

# Rollbacks

Instantly revert a Pages project to a previous successful production deployment.

## Signature / Usage

Dashboard: **Workers & Pages** > your Pages project > **Deployments** > **All deployments** > three-dot menu on the target > **Rollback to this deployment** > confirm in the dialog.

Snippet taken from https://developers.cloudflare.com/pages/configuration/api/ (list deployments to find a target):

```bash
curl "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT_ID/pages/projects/$PROJECT_NAME/deployments" \
	--request GET \
	--header "Authorization: Bearer $CLOUDFLARE_API_TOKEN"
```

## Notes

- Cloudflare's Pages landing page says "For new static sites and full-stack applications, start with Cloudflare Workers" (Workers supports static assets, framework guides and Git-connected builds); see the cloudflare-workers skill (static-assets/migrate-from-pages). Gradual Deployments are listed there as Workers-only.
- Any successfully built production deployment that has not been deleted is a valid rollback target. Deployments older than 30 days are deleted, except the 100 most recent and the current production deployment, and you cannot roll back to a deleted deployment (see Limits). After rolling back you can still roll forward to newer deployments. Preview deployments are not valid targets.
- The change to production is instant once confirmed. The source documents rollback only through the dashboard.
- For rollbacks and gradual deployments on Cloudflare Workers, see Workers Rollbacks (https://developers.cloudflare.com/workers/versions-and-deployments/rollbacks/).
- Source: https://developers.cloudflare.com/pages/configuration/rollbacks/ (fetched 2026-12-10, cloudflare-docs 9849621)

## Related

- [Preview deployments](./preview-deployments.md)
- [Branch deployment controls](./branch-build-controls.md)
