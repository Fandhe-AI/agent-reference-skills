<!-- source: https://code.claude.com/docs/en/claude-models-on-google-cloud-anthropic-managed.md / last verified: 2026-12-23 -->

# Claude Code with Claude Models on Google Cloud (Anthropic managed)

Use Claude Code with the Claude API that Anthropic runs through your Google Cloud project, with Google Cloud credentials, IAM, and Marketplace billing. It is a different offering from Google Cloud's Agent Platform (formerly Vertex AI), which Google manages.

## Signature / Usage

```bash
gcloud auth application-default login
```

`~/.claude/settings.json`:

```json
{
  "env": {
    "CLAUDE_CODE_USE_ANTHROPIC_GOOGLE_CLOUD": "1",
    "ANTHROPIC_GOOGLE_CLOUD_PROJECT": "my-project-id",
    "ANTHROPIC_GOOGLE_CLOUD_WORKSPACE_ID": "wrkspc_01ABCDEFGHIJKLMN"
  }
}
```

Pin model IDs for a team:

```json
{
  "env": {
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "claude-opus-5-5",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "claude-sonnet-5-5",
    "ANTHROPIC_DEFAULT_FABLE_MODEL": "claude-fable-5-1",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "claude-haiku-4-5-20251001"
  }
}
```

## Options / Props

| Variable | Required | Description |
| --- | --- | --- |
| `CLAUDE_CODE_USE_ANTHROPIC_GOOGLE_CLOUD` | Yes | `1` sends model requests to this provider |
| `ANTHROPIC_GOOGLE_CLOUD_WORKSPACE_ID` | Yes, unless `ANTHROPIC_GOOGLE_CLOUD_BASE_URL` is set | Workspace ID (starts with `wrkspc_`) |
| `ANTHROPIC_GOOGLE_CLOUD_PROJECT` | Recommended | Google Cloud project ID; falls back to `GOOGLE_CLOUD_PROJECT` |
| `ANTHROPIC_GOOGLE_CLOUD_LOCATION` | No | Location in the request URL; defaults to `global` |
| `ANTHROPIC_GOOGLE_CLOUD_BASE_URL` | No | Replaces the built base URL, e.g. with an LLM gateway; the API path such as `/v1/messages` is appended |
| `CLAUDE_CODE_SKIP_ANTHROPIC_GOOGLE_CLOUD_AUTH` | No | `1` when a gateway attaches the Google credentials itself |

## Notes

- Calling the Messages API directly on this platform is covered by the anthropic-api-core skill's platforms pages; this page covers routing the Claude Code CLI through it.
- Prerequisites: Claude Code v2.1.307+, a project with the account setup complete, the `roles/claude.user` IAM role for each account that runs Claude Code, the project ID and workspace ID, and the gcloud CLI unless you use a service account key file.
- With a service account key file, set `GOOGLE_APPLICATION_CREDENTIALS`. While that variable is set, Claude Code uses the named file and ignores the credentials saved by `gcloud auth application-default login`.
- Verify with `/status` (`claude auth status --text` in CI): the `API provider` line must contain `on Google Cloud`.
- For a team, put the `env` block in a managed settings file on each machine.
- Default aliases: `opus` is Opus 5.6, `sonnet` Sonnet 5.6, `haiku` Haiku 4.5.
- Not available: fast mode in the Claude Desktop Code tab, Remote Control and cloud sessions, claude.ai MCP connectors, channels, `/design-sync` and `/import`, and server-managed settings (use managed settings on each machine).
- Auto mode checks run by default; on v2.1.319+ confirm with `/status` (`Enabled` in the **Auto mode server** row).
- Troubleshooting: if the provider is not selected, check the variable is `1`, the version is 2.1.307+, and remove `CLAUDE_CODE_USE_BEDROCK`, `CLAUDE_CODE_USE_FOUNDRY`, and `CLAUDE_CODE_USE_ANTHROPIC_AWS` (`CLAUDE_CODE_USE_VERTEX` can stay set). `Google Cloud authentication failed`: check the project and workspace ID in `/status`, the `roles/claude.user` or `roles/claude.admin` role, and that the `claude.googleapis.com` service is enabled.
- Sources: https://code.claude.com/docs/en/claude-models-on-google-cloud-anthropic-managed.md and https://code.claude.com/docs/en/model-config.md, fetched 2026-12-23

## Related

- [google-vertex-ai.md](./google-vertex-ai.md)
- [claude-platform-on-aws.md](./claude-platform-on-aws.md)
