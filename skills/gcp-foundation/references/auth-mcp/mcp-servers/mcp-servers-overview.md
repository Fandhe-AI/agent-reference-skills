---
source: https://docs.cloud.google.com/mcp
---

# Google Cloud MCP servers documentation

Google and Google Cloud remote Model Context Protocol (MCP) servers let you use Google products and services in AI agents and applications. This page is the landing index of the MCP servers documentation.

## Signature / Usage

Documentation resources listed on the landing page:

| Section | Item | URL |
|---|---|---|
| Guides | Overview | https://docs.cloud.google.com/mcp/overview |
| Guides | Supported products | https://docs.cloud.google.com/mcp/supported-products |
| Reference | gcloud commands | https://docs.cloud.google.com/sdk/gcloud/reference/beta/services/mcp |
| Resources | Release notes | https://docs.cloud.google.com/mcp/release-notes |
| Resources | Quotas and limits | https://docs.cloud.google.com/mcp/quotas |

The gcloud command group for MCP is `gcloud beta services mcp`:

```
https://docs.cloud.google.com/sdk/gcloud/reference/beta/services/mcp
```

## Notes

- The MCP servers detail pages (Overview, Supported products, Release notes, Quotas and limits, gcloud reference) are not covered in fetched sources; only the landing page was available.
- Resource Manager remote MCP server (`https://cloudresourcemanager.googleapis.com/mcp`): the `search_projects` tool, plus `get_*_iam_policy` and `set_*_iam_policy` tools and the toolset endpoints `/mcp/projects`, `/mcp/folders`, and `/mcp/organizations` (Preview). The `set_*_iam_policy` tools overwrite the entire IAM policy of the resource: have the agent read the current policy with its `etag` first, and ask for confirmation before applying a change.
- This is the Google-hosted remote MCP server documentation. The MCP protocol itself is covered by the `mcp-spec` skill; configuring MCP servers in Claude Code is covered by `anthropic-claude-code-extend`.
- Source: https://docs.cloud.google.com/resource-manager/docs/use-resourcemanager-mcp (retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/mcp (retrieved 2026-11-14; text CC BY 4.0, code samples Apache 2.0)

## Related

- [../overview/authentication-overview.md](../overview/authentication-overview.md)
