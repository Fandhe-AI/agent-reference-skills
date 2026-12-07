---
source: https://docs.grok.com/build/settings/reference#toml-values
---

# config.toml: tools, sandbox, session

`[tools]`, `[toolset.*]`, `[sandbox]`, `sandbox.toml` custom profiles, `[session]`, `[cli]` and `[hints]` keys.

## Signature / Usage

Define custom profiles in `~/.grok/sandbox.toml` (user) or `.grok/sandbox.toml` (project). Activate with `[sandbox] profile = "…"` in `config.toml`, `--sandbox`, or `GROK_SANDBOX`.

```toml
[profiles.project]
extends = "workspace"
restrict_network = false
read_only = ["/data"]
read_write = ["/tmp/scratch"]
# Kernel-enforced deny (read + write/rename). Entries with *, ?, or [ are globs.
deny = ["/data/shared-secrets", "**/.env", "**/*.pem"]
```

## Options / Props

### `[tools]` and `[toolset.*]`

| Setting | Section | Values / default | Description |
| --- | --- | --- | --- |
| `respect_gitignore` | `[tools]` | `true` / `false` (default `false`) | When `true`, search and read tools skip gitignored files. |
| `disable_zdr_incompatible_tools` | `[tools]` | `true` / `false` (default `false`) | Restrict tools needing SpaceXSI-hosted output (video) under ZDR; without a configured output bucket they return setup guidance instead of generating. |
| `zdr_video_output_s3` | `[tools.zdr_video_output_s3]` | table | User-supplied S3 bucket for ZDR video output—see Video Output Storage under ZDR. |
| `file_toolset` | `[toolset]` | `standard` (default) \| `hashline` | File edit tool scheme. |
| `timeout_secs` | `[toolset.bash]` | seconds (default `120`) | Foreground bash command timeout. |
| `output_byte_limit` | `[toolset.bash]` | bytes (default `20000`) | Max captured bash output. |
| `max_timeout_secs` | `[toolset.bash]` | seconds (default `36000`) | Cap on model-requested foreground timeouts. |
| `proxy_endpoint` | `[toolset.web_fetch]` | URL | Egress proxy for `web_fetch`. |
| `allowed_domains` | `[toolset.web_fetch]` | string array | Domain allowlist override for `web_fetch`. |

### `[sandbox]` (`config.toml`)

| Setting | Values / default | Description |
| --- | --- | --- |
| `profile` | `off` (default) \| `workspace` \| `read-only` \| `strict` (or custom) | Filesystem sandbox profile. Custom profile names are defined in `sandbox.toml`. |
| `auto_allow_bash` | `true` / `false` (default `false`) | Skip bash permission prompts when a sandbox profile is active. |

### `sandbox.toml` custom profiles

| Setting | Values / default | Description |
| --- | --- | --- |
| `extends` | `workspace` (default if omitted) \| `devbox` \| `read-only` \| `strict` | Built-in profile to inherit. |
| `restrict_network` | `true` / `false` | Restrict network access (Linux seccomp when enforced). |
| `read_only` | path list | Additional read-only paths. |
| `read_write` | path list | Additional read-write paths. |
| `deny` | path or **glob** list | Kernel-enforced deny for read and write/rename. An entry is a glob if it contains `*`, `?`, or `[` (for example `**/.env`, `**/*.pem`). |

### `[session]`, `[cli]`, and `[hints]`

| Setting | Section | Values / default | Description |
| --- | --- | --- | --- |
| `auto_compact_threshold_percent` | `[session]` | `0–100` (default `85`) | Auto-compact when context usage reaches this percent. |
| `load_envrc` | `[session]` | `true` / `false` (default `true`) | Inject `.envrc` variables into bash. |
| `auto_update` | `[cli]` | `true` / `false` (default on when unset) | Check for CLI updates on launch. |
| `channel` | `[cli]` | `stable` (default) \| `alpha` \| `enterprise` | Release channel. Blank means `stable`. |
| `show_tips` | `[cli]` | `true` / `false` | Startup tips. |
| `new_session_worktree_mode` | `[hints]` | `ask` \| `always` \| `never` (default `never`) | Whether `/new` offers a worktree. |
| `fork_worktree_mode` | `[hints]` | `ask` \| `always` \| `never` (default `ask`) | Whether `/fork` offers a worktree. |

## Notes

- Built-in names (`off`, `workspace`, `read-only`, `strict`, `devbox`) cannot be redefined as custom profiles.
- A non-empty `deny` list is enforced at the kernel level when the sandbox can be applied. On Linux, read-deny requires `bubblewrap`.
- Operator guide: Sandbox (`/build/features/sandbox`). Managed pins: see Enterprise security controls.
- Grok Build's sandbox profiles are its own and differ from Claude Code sandboxing and OpenAI Codex sandbox modes (see anthropic-claude-code-admin, openai-codex).
- Source: https://docs.grok.com/build/settings/reference (retrieved 2026-12-07)

## Related

- [Environment variables](./settings-environment-variables.md)
- [ZDR video output storage](./zdr-video-storage.md)
- [Enterprise security controls](./enterprise-security-controls.md)
