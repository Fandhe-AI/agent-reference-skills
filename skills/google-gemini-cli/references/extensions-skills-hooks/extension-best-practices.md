---
source: https://geminicli.com/docs/extensions/best-practices
---

# Extension best practices

Guidance for developing, securing, releasing, testing, and troubleshooting Gemini CLI extensions.

## Signature / Usage

```text
my-extension/
├── package.json
├── tsconfig.json
├── gemini-extension.json
├── src/
│   ├── index.ts
│   └── tools/
└── dist/
```

```bash
cd my-extension
gemini extensions link .
```

Restrict powerful tools:

```json
{
  "name": "my-safe-extension",
  "excludeTools": ["run_shell_command(rm -rf *)"]
}
```

Validate inputs:

```typescript
// Example: Validating paths
if (!path.resolve(inputPath).startsWith(path.resolve(allowedDir) + path.sep)) {
  throw new Error('Access denied');
}
```

Secure sensitive settings:

```json
"settings": [
  {
    "name": "API Key",
    "envVar": "MY_API_KEY",
    "sensitive": true
  }
]
```

Release channels:

```bash
# Install the stable version (default branch)
gemini extensions install github.com/user/repo

# Install the development version
gemini extensions install github.com/user/repo --ref dev
```

## Notes

- Development: use TypeScript; keep source in `src/` and build artifacts in `dist/`; bundle dependencies with a tool like `esbuild` to reduce installation time and avoid conflicts. Changes are available after you rebuild and restart the session.
- `GEMINI.md`: focus on goals, be concise, provide brief examples of how the model should use specific tools or commands.
- Security: request only the permissions your MCP server needs; your MCP server runs on the user's machine, so always validate tool inputs; use `sensitive: true` so keys are stored in the system keychain and obfuscated in CLI output.
- Release: follow SemVer (Major: breaking changes such as renaming tools or changing arguments; Minor: new features; Patch: bug fixes and performance). Use Git branches for release channels. With GitHub Releases, archives should only contain necessary files (such as `dist/`, `gemini-extension.json`, `package.json`); exclude `node_modules/` and `src/`.
- Test: use `gemini extensions link` for manual verification (tools appear in the debug console (F12), custom commands resolve). For MCP servers, write unit tests (Vitest or Jest), mocking the transport layer.
- Troubleshooting "Extension not loading": check `gemini-extension.json` is in the root with valid JSON; the `name` field must match the extension directory name exactly; restart the CLI after changing the manifest or linking.
- Troubleshooting "MCP server failures": check the logs; run the server's `command` and `args` directly in a terminal; press F12 in interactive mode for the debug console.
- Troubleshooting "Command conflicts": user and project commands take precedence over extension commands; use the prefixed name (for example, `/extension.command`); run `/help` to see all commands and their sources.
- Gemini CLI extensions are a Gemini CLI mechanism, a different product from Claude Code plugins (anthropic-claude-code-extend), OpenAI Codex plugins (openai-codex), and OpenCode plugins (opencode-usage).
- Source: https://geminicli.com/docs/extensions/best-practices (v0.72.1, retrieved 2026-12-07)

## Related

- [writing-extensions.md](https://geminicli.com/docs/extensions/writing-extensions)
- [extension-releasing.md](./extension-releasing.md)
