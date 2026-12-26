# Connect Claude to Kubb Studio

## Signature / Usage

Add the Kubb Studio MCP connector to Claude, Claude Code, or another MCP client to run Kubb on your runners, look up generated code, and revoke access.

With the Kubb Studio connector, Claude can run Kubb on a runner connected to [Kubb Studio](https://kubb.studio), list the changed files, and find where Kubb generated a schema or operation. Kubb still runs on your machine, from the `kubb.config.ts` in the runner's project.

Watch [Claude Code, Cursor and Codex plugins for your OpenAPI spec](https://www.youtube.com/watch?v=QNMKxIMcRyo) on YouTube (2 min).

The connector is a remote [Model Context Protocol](https://modelcontextprotocol.io/) server at `https://mcp.kubb.studio/mcp`. Unlike the `kubb` CLI, it also works from clients without a shell, such as Claude on the web or Claude Desktop.

### Add the connector

#### Claude

- Open Settings, then Connectors.
- Select Add custom connector.
- Enter the URL `https://mcp.kubb.studio/mcp`. Leave the client ID and secret empty.

#### Claude Code

Run this in your terminal, then run `/mcp` in Claude Code to sign in:

```shell [Terminal]
claude mcp add --transport http kubb-studio https://mcp.kubb.studio/mcp
```

#### ChatGPT

- Open Plugins, select the plus button, then Add custom MCP server.
- Name it Kubb Studio, enter the URL `https://mcp.kubb.studio/mcp`, and choose OAuth. Leave the client ID and secret empty.

Whether you can add a custom server depends on your ChatGPT account and workspace settings.

#### Codex

Run these in your terminal, then use `/mcp` in the Codex CLI to check the connection:

```shell [Terminal]
codex mcp add kubb-studio --url https://mcp.kubb.studio/mcp
codex mcp login kubb-studio
```

#### Other clients

Add `https://mcp.kubb.studio/mcp` as a remote MCP server over Streamable HTTP. The client needs OAuth 2.1 with a client metadata document or dynamic client registration.

On its first call, the client opens Kubb Studio in your browser. Sign in, pick the organization, review the permissions, and select Approve. Studio shows the same steps with copy buttons under Settings › Organization › Integrations › Kubb Studio MCP, behind Connect a client.

Then ask in plain language, such as "Regenerate my API client with Kubb" or "Where did Kubb generate the Pet schema?". Claude and Claude Desktop show each result in a card: a run with its log and diff, a lookup with links to the Studio editor, or a list of runners, runs, or builds.

## Options / Props

### Tools

These tools only read:

| Tool | Returns |
| --- | --- |
| `kubb_find_generated_code` | Where Kubb generated a schema or operation, and which operations use a schema. Also lists a route or tag. |
| `kubb_search_options` | A plugin, adapter, or parser option with its default, choices, and current value. |
| `kubb_search_extensions` | Registry plugins, adapters, and parsers that match a `query`. |
| `kubb_list_extensions` | A runner's installed extensions and the registry update for each. |
| `kubb_list_runners` | The runners the client may use and whether each is online, plus each project's runners and newest run. |
| `kubb_list_runs` | Past runs, with who started each and through which client. |
| `kubb_list_builds` | Unexpired [build packages](../integrations/ci.md) with their install line, filtered by project, runner, or pull request. |
| `kubb_list_packages` | Packages with an installable version, with their dist-tags and newest version, filtered by name. |
| `kubb_get_run` | Waits for a run to end, then returns its status, changed files, diagnostics, and build. |

These tools change data:

| Tool | Does |
| --- | --- |
| `kubb_generate` | Starts a run that overwrites the generated files in the runner's checkout, or writes nothing with `dryRun`. Waits up to 50 seconds for the changed files. |
| `kubb_build` | Publishes a new [build package](../integrations/ci.md) version of the runner's project, like Build in the editor. Takes `bump`, `version`, or neither. Owners and admins only. |
| `kubb_start_runner` | Returns the command that starts the runner the client paired. With no runner yet, or with `newRunner`, it also returns a pairing code that pairs a runner in the client's sandbox or on your machine. The code works for 5 minutes. Start other runners from Studio or on their machine. |
| `kubb_stop_runner` | Stops a runner the client paired, keeping its pairing. Needs Kubb 5.34.0 or later on the runner. |
| `kubb_edit_config` | Sets an option in `kubb.config.ts` and regenerates. `input` points the config at another public spec URL. |
| `kubb_change_extensions` | Changes the registry extensions in `ids`, such as `plugin-zod` or a community `owner/slug`, then regenerates. `action: add` installs them and adds them to `kubb.config.ts`, with an HTTP client when a plugin such as `plugin-react-query` needs one. `update` moves them to the registry's pinned version. `remove` uninstalls them and takes them out of `kubb.config.ts`. Bundled extensions stay. |

- When `kubb_generate` or `kubb_build` names no runner, Claude asks you to pick one and approve. When a build takes longer than the call waits, the tool answers with its run, and `kubb_get_run` follows that run.
- `kubb_edit_config` and `kubb_change_extensions` work only on a runner the client paired with `kubb_start_runner`. For a runner you paired with `kubb studio start`, use the Studio editor or edit `kubb.config.ts`.
- `kubb_change_extensions` changes up to three extensions per call, so Claude calls it again for the rest.

#### Choices a call asks you to make

When a call leaves out a value, you pick it. A client that supports MCP forms (elicitation) shows a picker, with official and community extensions in separate sections. Other clients get the choices as text, and Claude asks in the chat.

| Call | You pick |
| --- | --- |
| `kubb_change_extensions` `add` without `ids` | Any number of official and community extensions you have not installed |
| `kubb_change_extensions` `remove` without `ids` | Any number of installed extensions, except adapters |
| `kubb_change_extensions` `update` without `ids` | Extensions with a newer version. Majors start unselected. A client without the picker applies every update except majors. |
| `kubb_change_extensions` `add`, for a plugin that needs a client | The HTTP client, `plugin-fetch` by default |
| `kubb_edit_config` with an option but no value | One of the option's choices |
| A config with several entries and none named | The entry, for `kubb_edit_config` and `kubb_change_extensions` |
| Several online runners the client paired | The runner, for `kubb_search_options`, `kubb_edit_config`, `kubb_list_extensions`, and `kubb_change_extensions` |

The add and remove pickers never list extensions that ship with `kubb`.

### Permissions

The approval page lists the permissions the client asks for. You can turn off any of them except `runner:generate`. A tool whose permission is off returns an error that names it. To grant it later, connect the client again.

| Permission | Lets the client | Default |
| --- | --- | --- |
| `runner:generate` | Run generations on your runners | On, required |
| `runner:pair` | Pair its own runners, then edit their `kubb.config.ts` and add or remove plugins. Those runners run only for that client | On |
| `runner:read` | List runners, projects, and runs, see which runners are connected, and read run results and the code index | On |
| `build:read` | List the organization's build packages | On |
| `build:create` | Start builds with `kubb_build`. Only owners and admins get it | On |
| `offline_access` | Stay connected until you disconnect it | On |

The client works in one organization and runs only your own runners and the ones it paired. `kubb_build` is the exception: an owner or admin can build on any Cloud Runner, self-hosted runner, or local runner of the organization.

#### What your runner shares

The runner's own [permissions](../integrations/studio.md) decide what leaves your machine, whatever the client was granted:
- Without `--allow-read`, a run has no diff and a dry run is refused.
- Without `--allow-read-input`, the runner sends no code index, and `kubb_find_generated_code` answers how to turn it on.
- Without `--allow-write`, a run leaves your output folder unchanged. With it, a run writes only to the config's output folders.
- With `--allow-exec` and `--allow-write`, a run without errors also runs your formatter, linter, and [`output.postGenerate`](../reference/configuration.md), which can change other files.

A runner paired with `kubb_start_runner` starts with `--allow-write`, `--allow-read`, `--allow-read-input`, `--allow-config-edit`, `--allow-add`, `--allow-remove`, `--allow-update`, and `--allow-input-edit`, but not `--allow-exec`. `kubb_change_extensions` changes `package.json` and the lockfile, and runs your package manager. Its install scripts can change any file.

A community extension comes from its author, not from Kubb. Its install scripts and its code run on your runner with the same access as Kubb. Add one only from an author you trust.

Studio does not store your spec or the content of your generated files, though a diagnostic can quote the part of the spec it is about. The [Kubb Studio privacy policy](https://kubb.studio/privacy) lists what a connected client can read and how long Studio keeps it.

## Notes

- Migration (5.40 → 5.42): `kubb_pair_runner` was folded into `kubb_start_runner` (5.41.6, #5013). `kubb search` / `kubb list` were removed from the CLI, while the MCP tools `kubb_search_extensions` and `kubb_list_extensions` stay (5.41.7, #5030).
- Migration (5.20 → 5.40): new page (5.32.0 removed `kubb mcp` / `@kubb/mcp` / the Claude Code plugin, and pointed clients without a shell to this connector instead, #4895).
- The former https://kubb.dev/docs/5.x/ai/mcp URL redirects to this connector page. The connector is a hosted server, not the local `kubb mcp` command: 5.32.0 removed `kubb mcp`, `@kubb/mcp` and the Kubb Claude Code plugin (#4895). An agent with a shell runs the `kubb` CLI directly, and a client without one uses this connector. To migrate, run `/plugin uninstall kubb`, remove the `kubb` entry from your MCP client config, and uninstall `@kubb/mcp`.
- Source: https://kubb.studio/docs/integrations/mcp (retrieved 2026-12-26; converted from the rendered page, which has no version pin). The former https://kubb.dev/docs/5.x/ai/studio answers with a 301 redirect to it.

### Before you connect

- A [Kubb Studio](https://kubb.studio) organization on the Pro plan. On a lower plan, every tool returns an error that links to the billing page. Without Pro, let your editor's agent run the `kubb` CLI and read its [plain output](../commands/generate.md).
- A project with a `kubb.config.ts` and Kubb 5.31.0 or later. Studio refuses runners on older versions.
- One runner connected to Studio. Until then, `kubb_list_runners` returns an empty list. Run [`kubb studio start`](../integrations/studio.md) in the project, or let the client pair its own runner with `kubb_start_runner`. Pairing connects a new runner to Studio with a one-time code.

### Revoke access

- In Studio, open Settings › Organization › Integrations › Kubb Studio MCP.

On the Sessions tab, find the client and select Revoke.

- To remove the connector from Claude as well, delete it under Settings, Connectors.

The client's next call fails, its unused pairing codes stop working, and the runners it paired are disconnected. You can revoke the clients you connected, and owners and admins can revoke any member's.

### Limits

- 100 requests a minute per connected client.
- A run's result, file hashes, and code index stay available for one hour. After that, start a new run.
- `kubb_list_runs` lists runs for 90 days.
- `kubb_list_builds`, `kubb_list_packages`, `kubb_list_runs`, `kubb_search_extensions`, and `kubb_search_options` answer 20 items at a time. The client asks for the next page with the `cursor` the answer gives.
- `kubb_generate` runs the first entry of a config with several, unless the call names one with `entry`.

## Related

- [AI overview](./overview.md)
- [kubb studio](../commands/studio.md)
- [permissions](../reference/permissions.md)
