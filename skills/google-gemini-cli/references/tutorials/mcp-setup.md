---
source: https://geminicli.com/docs/cli/tutorials/mcp-setup
---

# Set up an MCP server

Connect Gemini CLI to external services by adding the GitHub MCP server (run through Docker) to `settings.json` and using its tools.

## Signature / Usage

Store the token in the environment (macOS/Linux):

```bash
export GITHUB_PERSONAL_ACCESS_TOKEN="github_pat_..."
```

Windows (PowerShell):

```powershell
$env:GITHUB_PERSONAL_ACCESS_TOKEN="github_pat_..."
```

Add the `mcpServers` block to `~/.gemini/settings.json` (or the project-specific `.gemini/settings.json`):

```json
{
  "mcpServers": {
    "github": {
      "command": "docker",
      "args": [
        "run",
        "-i",
        "--rm",
        "-e",
        "GITHUB_PERSONAL_ACCESS_TOKEN",
        "ghcr.io/github/github-mcp-server:latest"
      ],
      "env": {
        "GITHUB_PERSONAL_ACCESS_TOKEN": "${GITHUB_PERSONAL_ACCESS_TOKEN}"
      }
    }
  }
}
```

Verify the connection after restarting Gemini CLI:

```text
/mcp list
```

Reload server tools:

```text
/mcp reload
```

## Notes

- Prerequisites: Gemini CLI installed; Docker (required for this example, as many MCP servers run as containers); a GitHub Personal Access Token with repo permissions.
- Create a [fine-grained PAT](https://github.com/settings/tokens?type=beta) with **Read** access to **Metadata** and **Contents**, and **Read/Write** access to **Issues** and **Pull Requests**.
- The `command` is `docker` and the rest are arguments. The local environment variable is mapped into the container so the secret is not hardcoded in the config file.
- `/mcp list` should show `✓ github: docker ... - Connected`. If `Disconnected` or an error appears, check that Docker is running and the token is valid.
- Example prompts: `List the open PRs in the google/gemini-cli repository.` (the agent calls `mcp_github_list_pull_requests`) and `Create an issue in my repo titled "Bug: Login fails" with the description "See logs".`
- Troubleshooting: if the server will not start, run the docker command manually to see errors (for example "image not found"); if tools are not found, run `/mcp reload`.
- See the MCP servers reference for SSE and HTTP transports for remote servers. Official MCP server list: https://github.com/modelcontextprotocol/servers
- This configures Gemini CLI as an MCP client via its own `settings.json`; Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex) and OpenCode (opencode-usage) use different configuration files, and the protocol itself is covered by mcp-spec.
- Source: https://geminicli.com/docs/cli/tutorials/mcp-setup (v0.72.1)

## Related

- web-tools.md (https://geminicli.com/docs/cli/tutorials/web-tools; added to this skill in a later split PR)
- [skills-getting-started.md](./skills-getting-started.md)
