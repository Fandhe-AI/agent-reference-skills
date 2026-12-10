# vercel mcp

Configure MCP clients (Claude Code, Cursor, VS Code with Copilot, Claude.ai) to use Vercel's hosted MCP endpoint at `https://mcp.vercel.com`.

## Signature / Usage

```bash
vercel mcp
vercel mcp --clients "Cursor,VS Code with Copilot"
```

## Options / Props

| Name | Description |
|------|-------------|
| `--clients` | Comma-separated list of MCP clients to set up; required in non-interactive environments. Supported: `Claude Code`, `Claude.ai and Claude for desktop`, `Cursor`, `VS Code with Copilot` |
| `--project` | Removed in vercel@68.4.0 (see Notes). The docs page still describes it as configuring project-specific MCP access (`https://mcp.vercel.com/<org>/<project>`) for the linked project |

## Notes

- Does not deploy any MCP server; only adjusts client-side configuration on your machine
- For Claude.ai and Claude for desktop, prints manual setup instructions
- For Claude Code, adds Vercel MCP to the client; for Cursor and VS Code with Copilot, opens the client's one-click installer and you follow the prompts there; for other clients see the Vercel MCP setup docs
- Without `--clients`, launches an interactive client picker; in non-interactive environments such as CI, `--clients` is required
- The docs page still describes `--project` as scoping the MCP session to the linked project (run `vercel link` first); the release notes below remove it
- `vercel mcp --clients "Cursor,VS Code with Copilot"` configures the listed clients without the picker. In non-interactive mode without `--clients`, `vercel mcp` fails with a `missing_clients` error
- Release notes (vercel@68.4.0): the `--project` option was removed from `vercel mcp`. Project-specific Vercel MCP URLs (`https://mcp.vercel.com/<team>/<project>`) are being removed. Run `vercel mcp` without `--project` to set up the shared `https://mcp.vercel.com` endpoint, and remove any `vercel-<project>` MCP server entries that an earlier `vercel mcp --project` added. `vercel mcp --project` now exits with code 2 as an unknown option, and the non-interactive JSON result no longer includes `next`
- After the command finishes, complete any authentication the client asks for (in Claude Code, run `/mcp`)
- Source: https://vercel.com/docs/cli/mcp (fetched 2026-12-10)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-10)

## Related

- [link.md](./link.md)
