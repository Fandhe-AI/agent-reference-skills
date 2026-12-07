---
source: https://geminicli.com/docs/extensions/writing-extensions
---

# Build Gemini CLI extensions

Step-by-step guide to creating an extension from a template, adding settings, a custom command, a `GEMINI.md` context file, and an Agent Skill, and linking it for local development.

## Signature / Usage

```bash
gemini extensions new my-first-extension mcp-server
```

```text
my-first-extension/
├── example.js
├── gemini-extension.json
└── package.json
```

`gemini-extension.json`:

```json
{
  "name": "mcp-server-example",
  "version": "1.0.0",
  "mcpServers": {
    "nodeServer": {
      "command": "node",
      "args": ["${extensionPath}${/}example.js"],
      "cwd": "${extensionPath}"
    }
  }
}
```

`example.js`:

```javascript
/**
 * @license
 * Copyright 2025 Google LLC
 * SPDX-License-Identifier: Apache-2.0
 */

import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { z } from 'zod';

const server = new McpServer({
  name: 'prompt-server',
  version: '1.0.0',
});

// Registers a new tool named 'fetch_posts'
server.registerTool(
  'fetch_posts',
  {
    description: 'Fetches a list of posts from a public API.',
    inputSchema: z.object({}).shape,
  },
  async () => {
    const apiResponse = await fetch(
      'https://jsonplaceholder.typicode.com/posts',
    );
    const posts = await apiResponse.json();
    const response = { posts: posts.slice(0, 5) };
    return {
      content: [
        {
          type: 'text',
          text: JSON.stringify(response),
        },
      ],
    };
  },
);

const transport = new StdioServerTransport();
await server.connect(transport);
```

Step 3, add a setting:

```json
{
  "name": "mcp-server-example",
  "version": "1.0.0",
  "settings": [
    {
      "name": "API Key",
      "description": "The API key for the service.",
      "envVar": "MY_SERVICE_API_KEY",
      "sensitive": true
    }
  ],
  "mcpServers": {
    // ...
  }
}
```

Step 4, link:

```bash
cd my-first-extension
npm install
```

```bash
gemini extensions link .
```

Step 5, custom command:

```bash
mkdir -p commands/fs
```

```powershell
New-Item -ItemType Directory -Force -Path "commands\fs"
```

`commands/fs/grep-code.toml`:

```toml
prompt = """
Please summarize the findings for the pattern `{{args}}`.

Search Results:
!{grep -r {{args}} .}
"""
```

Step 6, `GEMINI.md`:

```markdown
# My First Extension Instructions

You are an expert developer assistant. When the user asks you to fetch
posts, use the `fetch_posts` tool. Be concise in your responses.
```

```json
{
  "name": "my-first-extension",
  "version": "1.0.0",
  "contextFileName": "GEMINI.md",
  "mcpServers": {
    "nodeServer": {
      "command": "node",
      "args": ["${extensionPath}${/}example.js"],
      "cwd": "${extensionPath}"
    }
  }
}
```

Step 7 (optional), Agent Skill:

```bash
mkdir -p skills/security-audit
```

```powershell
New-Item -ItemType Directory -Force -Path "skills\security-audit"
```

`skills/security-audit/SKILL.md`:

```markdown
---
name: security-audit
description:
  Expertise in auditing code for security vulnerabilities. Use when the user
  asks to "check for security issues" or "audit" their changes.
---

# Security Auditor

You are an expert security researcher. When auditing code:

1. Look for common vulnerabilities (OWASP Top 10).
2. Check for hardcoded secrets or API keys.
3. Suggest remediation steps for any findings.
```

## Options / Props

| Feature | What it is | Invoked by |
| --- | --- | --- |
| MCP server | A standard way to expose new tools and data sources to the model. Also supports MCP resources (can replace custom commands) and system instructions (can replace custom context). | Model |
| Custom commands | A shortcut (like `/my-cmd`) that executes a pre-defined prompt or shell command. | User |
| Context file (`GEMINI.md`) | A markdown file loaded into the model's context at the start of every session. | CLI provides to model |
| Agent skills | A specialized set of instructions and workflows that the model activates only when needed. | Model |
| Hooks | Intercept and customize CLI behavior at specific lifecycle events (for example, before/after a tool call). | CLI |
| Custom themes | A set of color definitions to personalize the CLI UI. | User (via /theme) |

## Notes

- Prerequisites: Gemini CLI installed and a basic understanding of Node.js.
- `${extensionPath}` is replaced with the absolute path to your extension's directory.
- When a user installs an extension with settings, Gemini CLI prompts for the "API Key"; the value is stored in the system keychain (because `sensitive` is true) and injected into the MCP server's process as the `MY_SERVICE_API_KEY` environment variable.
- Environment Variable Sanitization: sensitive environment variables are filtered out by default; extensions only have access to variables explicitly declared in the `settings` array using `envVar`, plus a few standard safe variables.
- `link` creates a symbolic link from the Gemini CLI extensions directory to your development directory; changes are reflected immediately. Restart your Gemini CLI session to use the new `fetch_posts` tool; test by asking "fetch posts".
- `/fs:grep-code "some pattern"` runs the example command after restart.
- Gemini CLI automatically discovers skills bundled with your extension; the model activates them when it identifies a relevant task.
- Gemini CLI extensions are a Gemini CLI mechanism, a different product from Claude Code plugins (anthropic-claude-code-extend), OpenAI Codex plugins (openai-codex), and OpenCode plugins (opencode-usage).
- Source: https://geminicli.com/docs/extensions/writing-extensions (v0.72.1, retrieved 2026-12-07)

## Related

- [extension-manifest.md](./extension-manifest.md)
- [extension-best-practices.md](./extension-best-practices.md)
- [extension-releasing.md](./extension-releasing.md)
- [creating-agent-skills.md](./creating-agent-skills.md)
