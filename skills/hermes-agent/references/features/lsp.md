# LSP — Semantic Diagnostics

Hermes runs real language servers (ty, tsrs, gopls, rust-analyzer, clangd and more; pyright and typescript-language-server remain as fallbacks) as background subprocesses and feeds their semantic diagnostics into the post-write check used by `write_file` and `patch`. The agent sees the errors an edit introduced (type errors, undefined names, missing imports).

## Signature / Usage

```bash
hermes lsp status          # service state + per-server install status
hermes lsp list            # registry, optionally --installed-only
hermes lsp install <id>    # eagerly install one server
hermes lsp install-all     # try every server with a known recipe
hermes lsp restart         # tear down running clients
hermes lsp which <id>      # print resolved binary path
```

```json
{
  "bytes_written": 42,
  "lint": {"status": "ok", "output": ""},
  "lsp_diagnostics": "LSP diagnostics introduced by this edit:\n<diagnostics file=\"/path/to/foo.py\">\nERROR [42:5] Cannot find name 'foo' [reportUndefinedVariable] (Pyright)\n</diagnostics>"
}
```

Adapted (not in the official docs): comments shortened or omitted, `initialization_options` left empty, and the `typescript` server entry omitted.

```yaml
lsp:
  enabled: false
  wait_mode: document      # "document" or "full"
  wait_timeout: 5.0        # max seconds for each verdict an edit waits for
  warmup_timeout: 0        # extra budget for the first request to a cold server
  broken_retry_seconds: 0  # 0 = broken until `hermes lsp restart`
  exclude_roots: []        # globs of workspace roots where no server runs
  trusted_workspaces: []   # e.g. ["~/code/my-app"]
  install_strategy: manual # manual | auto | off (same as manual)
  package_manager: npm     # npm | pnpm | yarn
  idle_timeout: 600        # seconds; 0 disables reaping; values below 30 clamp to 30
  servers:
    pyright:
      disabled: false
      command: ["/abs/path/to/pyright-langserver", "--stdio"]
      env: { PYRIGHT_LOG_LEVEL: "info" }
      initialization_options: {}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `lsp.enabled` | boolean | `false` | `true` turns the subsystem on; off by default |
| `lsp.wait_mode` | string | `document` | `document` or `full` |
| `lsp.wait_timeout` | number | `5.0` | Max seconds for each verdict an edit waits for: the post-edit check and, when it is needed for comparison, the pre-edit one |
| `lsp.warmup_timeout` | number | `0` | Extra budget for the first request to a cold server |
| `lsp.broken_retry_seconds` | number | `0` | `0` = broken until `hermes lsp restart` |
| `lsp.exclude_roots` | list | `[]` | Globs of workspace roots where no server runs |
| `lsp.trusted_workspaces` | list | `[]` | e.g. `["~/code/my-app"]` |
| `lsp.install_strategy` | string | `manual` | `manual` (and `off`): use servers already in `<HERMES_HOME>/lsp/bin` (or, for the Python servers, Hermes' managed tool environment), on `PATH` or pinned with `lsp.servers.<id>.command`, download nothing; `auto`: also install a missing server on first use |
| `lsp.package_manager` | string | `npm` | `npm`, `pnpm` or `yarn` |
| `lsp.idle_timeout` | number (seconds) | `600` | `0` disables reaping; values below 30 clamp to 30 |
| `lsp.servers.<id>.disabled` | boolean | `false` | Disable one language server |
| `lsp.servers.<id>.command` | list | — | e.g. `["/abs/path/to/pyright-langserver", "--stdio"]` |
| `lsp.servers.<id>.env` | map | — | e.g. `{ PYRIGHT_LOG_LEVEL: "info" }` |
| `lsp.servers.<id>.initialization_options` | map | `{}` | — |
| `lsp.servers.<id>.extensions` | list | — | Custom servers only (required) |
| `lsp.servers.<id>.root_markers` | list | — | Custom servers only (optional) |
| `lsp.servers.<id>.language_id` | string | — | Custom servers only (optional) |
| `lsp.servers.<id>.description` | string | — | Custom servers only (optional) |

Per-server keys: `disabled`, `command`, `env`, `initialization_options`. Custom servers (any non-built-in key under `lsp.servers`) need `command` and `extensions`; optional `root_markers`, `language_id`, `description`, `env`, `initialization_options`. Custom servers are matched before built-ins and never auto-installed.

## Supported languages

| Language | Server | Auto-install |
|----------|--------|--------------|
| Python | `ty` (Astral), then `pyright-langserver` | pip (ty), npm (pyright) |
| TypeScript / JavaScript / JSX / TSX | `tsrs` (TypeScript 7 checker in Rust), then `typescript-language-server` | npm |
| Vue | `@vue/language-server` (pinned to 2) | npm |
| Svelte | `svelte-language-server` | npm |
| Astro | `@astrojs/language-server` | npm |
| Go | `gopls` | `go install` |
| Bash / Zsh | `bash-language-server` | npm |
| YAML | `yaml-language-server` | npm |
| PHP | `intelephense` | npm |
| Dockerfile | `dockerfile-language-server-nodejs` | npm |
| Rust | `rust-analyzer` | manual (rustup) |
| C / C++ | `clangd` | manual (LLVM) |
| Lua | `emmylua_ls` when installed, else `lua-language-server` | manual |
| Laravel Blade | `laravel-lsp` | manual (composer) |
| OCaml | `ocaml-lsp` | manual (opam) |
| Terraform | `terraform-ls` | manual |
| Dart | `dart language-server` | manual |
| Haskell | `haskell-language-server` | manual (ghcup) |
| Julia | `julia` + LanguageServer.jl | manual |
| Clojure | `clojure-lsp` | manual |
| Nix | `nixd` | manual |
| Zig | `zls` | manual |
| Gleam | `gleam lsp` | manual |
| Elixir | `elixir-ls` | manual |
| Prisma | `prisma language-server` | manual |
| Kotlin | `kotlin-language-server` | manual |
| Java | `jdtls` | manual |
| PowerShell | `PowerShellEditorServices` (`pwsh` host) | manual (release zip; `lsp.servers.powershell.command`, `<HERMES_HOME>/lsp/PowerShellEditorServices`, or `PSES_BUNDLE_PATH`) |

## Notes

- LSP runs only inside a git workspace; elsewhere it stays dormant and falls back to the in-process syntax check. The check is layered: syntax first, LSP second; any LSP failure falls back silently. Each write is performed, then the new content is sent to the language server; the write waits for the verdict only while the whole tool call stays under about 80 ms. Hermes asks for the verdict directly where supported (a document pull or a synchronous diagnostics request; the default Python and TypeScript checkers, ty and tsrs, are native binaries that usually reply to a warm edit in under 20 ms, so the verdict lands in the write's own result), compares it with the verdict on the pre-edit content and keeps only the new diagnostics.
- A verdict inside that window appears in the tool result's `lsp_diagnostics`. A slower one (cold server, very large file) is attached to the session's **next** tool result, labelled `LSP diagnostics introduced by your earlier edit of <path>`. If the model tries to finish the turn while a check is still running, Hermes waits up to 5 s; any problems found go to the model as a new message before the answer is accepted (so a one-shot `hermes chat -q` run still sees them). Earlier messages are never rewritten. A late verdict is dropped when the file was changed since by something other than `write_file` / `patch` (a shell command, a script, an editor), because it would describe code the agent no longer has. If the same file is edited again before its check finishes, the newer check runs against the older edit's baseline, so errors the first edit introduced are still reported unless the second edit fixed them.
- Workspace trust: a workspace is untrusted unless it is the git worktree you launched Hermes in (including `hermes -w`, a Desktop/TUI project, a gateway `terminal.cwd`) or listed under `lsp.trusted_workspaces`. Cron jobs and Kanban workers get no automatic trust. In an untrusted workspace only ty (`untrustedWorkspace: true`), pyright (managed Python, not the project's venv), tsrs (unchanged), typescript-language-server (pinned to the TypeScript next to the server), svelte-language-server (`isTrusted: false`), bash-language-server, yaml-language-server, dockerfile-ls, intelephense and clangd start; every other server (rust-analyzer, gopls, jdtls, etc.) is skipped, and `hermes lsp status` marks them `[trusted workspaces only]`. Post-write shell linters (`npx --no-install tsc`, `rustfmt --check`) are skipped likewise on local backends.
- Installs land in `<HERMES_HOME>/lsp/bin/` and `<HERMES_HOME>/lsp/node_modules/`; nothing is installed to shared locations. `typescript` is installed as `typescript@6` alongside the server; Vue 3.x servers do not publish diagnostics (hybridMode false on 2.x).
- Servers are lazy-spawned (1-3 seconds typical, 10+ for rust-analyzer cold); a server that never answers costs at most `2 x wait_timeout` per edit. Multi-root servers (currently ty and pyright) run as a single process. Servers are released when their worktree is removed.
- Where a language lists two servers, the first serves the file and the second takes over when the first is disabled (`lsp.servers.ty.disabled: true`), cannot be installed, or fails for that project (crash, timeout). Pinning a server's binary with `lsp.servers.<id>.command` makes that server the first choice, so `lsp.servers.pyright.command: [...]` keeps a project on pyright. Disabling the second server turns the language off entirely (`lsp.servers.typescript.disabled: true` also stops tsrs; `lsp.servers.pyright.disabled: true` also stops ty).
- The fast checker steps aside for projects that depend on the old one: tsrs implements TypeScript 7, so a project whose `tsconfig.json` (or anything it extends or references) sets `baseUrl`, `outFile`, `downlevelIteration`, `ignoreDeprecations`, `target: es5`, `moduleResolution: node`/`node10`/`classic`, `module: amd`/`umd`/`system`/`none`, or turns off `esModuleInterop`, `allowSyntheticDefaultImports` or `alwaysStrict` gets typescript-language-server; ty does not read pyright's settings, so a project with `pyrightconfig.json`, `[tool.pyright]` or `[tool.basedpyright]` gets pyright unless it also configures ty (`ty.toml` or `[tool.ty]`). In an untrusted workspace ty runs with `untrustedWorkspace: true` (no uv project integration); tsrs is unchanged (it loads no tsserver plugins, does no type acquisition and runs no project code).
- For Python, missing-attribute reports on `self` inside a class whose name ends in `Mixin` are not shown (the host class defining those attributes is not visible to the checker).
- `bash-language-server` delegates diagnostics to `shellcheck`; without `shellcheck` on PATH Hermes does not start it at all. Install it or `hermes lsp status` shows `Backend warnings`.
- A crashed server is added to the broken set until `hermes lsp restart` (or `broken_retry_seconds`). Logs: `~/.hermes/logs/agent.log` (`[agent.lsp.client]`).
- `lsp.enabled: false` disables the subsystem; disable one language with `lsp.servers.<id>.disabled: true`.
- Off by default (v1.0.8): upgrading to config version 60 turns language servers off once, even if previously enabled, and sets downloads to manual (installed binaries and server settings are kept). Opt in with `hermes config set lsp.enabled true` and restart; downloads are a separate opt-in (`hermes config set lsp.install_strategy auto`).
- Even when enabled, Hermes skips the home directory and its ancestors, the Hermes home, its cache and the shared scratch directory (repositories inside scratch still work).
- For `.ts`, `.go` and `.rs` files with no runnable language server, the per-file shell linter (`npx --no-install tsc`, `go vet`, `rustfmt --check`) runs instead; a `.ts` file under a `tsconfig.json` is not shell-linted (use a language server or `tsc -p tsconfig.json`), and `tsc` / `rustfmt` are skipped when the terminal's current directory is untrusted (local backend).
- Source: https://hermesagent.com/docs/user-guide/features/lsp (pinned to v1.0.3, retrieved 2026-12-13; updated to v1.0.8, 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)

### Migration (v0.22 -> v0.23)

- v0.22.2 described a blocking flow (capture baseline, write, re-query, report new diagnostics). v0.23.1 sends content after the write and waits only ~80 ms; slower verdicts are deferred to the next tool result.

## Related

- [Tools](./tools.md)
- [Hooks](../automation/hooks.md)
