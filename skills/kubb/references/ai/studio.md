# Kubb Studio connector (connect Claude to Kubb Studio)

The Kubb Studio connector is a remote MCP server at `https://mcp.kubb.studio/mcp`. Claude runs Kubb on a runner paired with Kubb Studio, lists the changed files, and finds a schema or operation by where its code was generated. Kubb itself runs on your machine, and the runner generates from the `kubb.config.ts` in its own checkout. The connector needs a Kubb Studio account. Without one, have the agent in your editor run the `kubb` CLI instead (plain output).

## Signature / Usage

Prerequisites: a [Kubb Studio](https://kubb.studio) account; a project with `kubb.config.ts` and Kubb 5.30.1 or later (5.31.0 for dry run and tag search, 5.34.0 for `kubb_stop_runner`); and one paired runner (run `kubb studio start` in the project, or let the client pair its own runner with `kubb_pair_runner`).

In Claude (web / desktop), go to **Settings** › **Connectors** › **Add custom connector** and enter the URL `https://mcp.kubb.studio/mcp` (leave client ID / secret empty). In Claude Code, run the following in a terminal and sign in with `/mcp`.

```shell
claude mcp add --transport http kubb-studio https://mcp.kubb.studio/mcp
```

For other clients, add `https://mcp.kubb.studio/mcp` as a Streamable HTTP remote MCP server. The client must support OAuth 2.1 (client metadata document or dynamic client registration). The first call opens a browser; sign in, choose the organization, review the permissions and press **Approve**.

### Tools

| Tool | What it does | Changes data |
| --- | --- | --- |
| `kubb_find_generated_code` | Finds where Kubb generated a schema or operation, and the operations that use a schema. Also lists routes / tags | No |
| `kubb_search_options` | Finds plugin / adapter / parser options with their defaults, choices and current values | No |
| `kubb_search_extensions` | Searches registry extensions by word (like `kubb search`, `query` is required) | No |
| `kubb_list_extensions` | Lists the runner's installed extensions and registry updates (like `kubb list`) | No |
| `kubb_list_runners` | Lists the runners the client can use and whether they are online, plus the organization's projects and latest runs | No |
| `kubb_list_runs` | Lists past runs, with who started them and the client | No |
| `kubb_list_builds` | Lists the organization's unexpired build packages and their install lines | No |
| `kubb_get_run` | Waits for a run and returns its status, changed files, diagnostics and build | No |
| `kubb_pair_runner` | Returns a one-time pairing code valid for 5 minutes and the `kubb studio start` command | Yes |
| `kubb_start_runner` | Starts a runner (a Docker runner inside Studio; for a local runner it returns the `kubb studio start` command) | Yes |
| `kubb_stop_runner` | Stops an online runner (the pairing stays). The runner must be Kubb 5.34.0 or later | Yes |
| `kubb_generate` | Starts a run on a runner. `dryRun` previews the changes and writes nothing | Yes |
| `kubb_build` | Builds the runner's project and publishes it as a new build package. Takes `bump` / `version` | Yes |
| `kubb_save_config` | Changes `kubb.config.ts` options with `set` and regenerates. `input` points it at another public spec URL | Yes |
| `kubb_add_extensions` | Installs the registry extensions in `ids`, adds them to the config and regenerates | Yes |
| `kubb_update_extensions` | Updates `ids` (or the selected ones) to the registry's pinned versions and regenerates | Yes |
| `kubb_remove_extensions` | Removes and uninstalls the extensions in `ids` from the config and regenerates. Extensions bundled with `kubb` stay | Yes |

`kubb_get_run_log` is for the run card in Claude / Claude Desktop and is not called by the model. `kubb_generate` overwrites the generated files in the runner's checkout. `kubb_save_config` and the three extension tools work only on a runner the client paired itself with `kubb_pair_runner` (for a runner paired with `kubb studio start`, use the Studio editor or edit `kubb.config.ts`). The extension tools take at most 3 extensions per call.

### Permissions

The approval page lists the permissions the client requests (everything except `runner:generate` can be turned off before approving).

| Permission | Lets the client | Default |
| --- | --- | --- |
| `runner:generate` | Run generation on a runner | On, required |
| `runner:create` | Pair its own runner and change that runner's `kubb.config.ts` and plugins (that runner belongs to that client only) | On |
| `runner:read` | Read the list of runners, projects and runs, the connection state, run results and the generated-code index | On |
| `build:read` | List the organization's build packages | On |
| `build:create` | Start a build with `kubb_build` (owners / admins only) | On |
| `offline_access` | Keep the connection until you disconnect | On |

A tool whose permission is off returns an error that names the permission (reconnect the client to grant it). The runner's own `--allow-*` flags decide what is shared: without `--allow-read` only paths and hashes are available, with no diff or dry run; `--allow-read-input` adds the parsed spec and the code index; without `--allow-write` the output folder does not change; `--allow-exec` together with `--allow-write` runs formatters, linters and `output.postGenerate`. A runner paired with `kubb_pair_runner` starts with `--allow-write` / `--allow-read` / `--allow-read-input` / `--allow-config-edit` / `--allow-add` / `--allow-remove` / `--allow-update` / `--allow-input-edit`, and has no `--allow-exec`.

## Notes

- Disconnect: in Studio, **Revoke** under **Settings › Organization › Integrations › Kubb Studio MCP** › **Sessions**. The next call fails, unused pairing codes become invalid, and the runners that client paired are disconnected.
- Limits: 100 requests per minute per client. Run results, file hashes and the code index are kept for 1 hour, and `kubb_list_runs` for 90 days. `kubb_generate` runs the first entry of a multi-entry config unless you give `config`.
- Community extensions belong to their authors; their install scripts and code run on the runner with the same permissions as Kubb. Add only extensions from authors you trust.
- Not confirmed by the official docs: the MCP connector here is a remote server on the Studio side, separate from the local stdio `kubb mcp` that 5.32.0 removed.
- Migration (5.20 → 5.40): new page (5.32.0 removed `kubb mcp` / `@kubb/mcp` / the Claude Code plugin, and pointed clients without a shell to this connector instead, #4895).
- Source: https://kubb.dev/docs/5.x/ai/studio (kubb@5.40.0, docs/5.x/ai/studio.md, retrieved 2026-12-10)

## Related

- [docs.md](./docs.md)
- [studio (command)](../commands/studio.md)
- [mcp.md](./mcp.md)
