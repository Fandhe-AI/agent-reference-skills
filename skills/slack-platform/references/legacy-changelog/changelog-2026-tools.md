---
source:
  - https://docs.slack.dev/changelog/2026/01/22/slack-cli
  - https://docs.slack.dev/changelog/2026/02/05/slack-cli
  - https://docs.slack.dev/changelog/2026/02/19/slack-cli
  - https://docs.slack.dev/changelog/2026/03/05/slack-cli
  - https://docs.slack.dev/changelog/2026/03/19/slack-cli
  - https://docs.slack.dev/changelog/2026/04/10/slack-cli
  - https://docs.slack.dev/changelog/2026/05/18/py-slack-sdk
  - https://docs.slack.dev/changelog/2026/05/19/slack-cli
  - https://docs.slack.dev/changelog/2026/06/03/java-slack-sdk
  - https://docs.slack.dev/changelog/2026/06/03/slack-cli
  - https://docs.slack.dev/changelog/2026/06/18/slack-cli
  - https://docs.slack.dev/changelog/2026/06/30/py-slack-sdk
  - https://docs.slack.dev/changelog/2026/06/30/slack-cli
  - https://docs.slack.dev/changelog/2026/07/14/node-slack-sdk-release
  - https://docs.slack.dev/changelog/2026/07/15/bolt-js-release
  - https://docs.slack.dev/changelog/2026/07/21/slack-cli
  - https://docs.slack.dev/changelog/2026/07/30/slack-cli
  - https://docs.slack.dev/changelog/2026/07/31/slack-skills-plugin
  - https://docs.slack.dev/changelog/2026/08/28/slack-cli
  - https://docs.slack.dev/changelog/2026/09/15/slack-cli
  - https://docs.slack.dev/changelog/2026/09/30/node-sdk
  - https://docs.slack.dev/changelog/2026/10/01/java-sdk
  - https://docs.slack.dev/changelog/2026/10/01/py-sdk
  - https://docs.slack.dev/changelog/2026/10/02/slack-cli
  - https://docs.slack.dev/changelog/2026/10/13/slack-cli
  - https://docs.slack.dev/changelog/2026/10/22/slack-cli
  - https://docs.slack.dev/changelog/2026/10/30/slack-cli
  - https://docs.slack.dev/changelog/2026/11/04/slack-cli
  - https://docs.slack.dev/changelog/2026/11/04/slack-skills-plugin
  - https://docs.slack.dev/changelog/2026/11/13/slack-cli
  - https://docs.slack.dev/changelog/2026/11/17/slack-skills-plugin
  - https://docs.slack.dev/changelog/2026/11/27/slack-skills-plugin
  - https://docs.slack.dev/changelog/2026/12/07/slack-cli
  - https://docs.slack.dev/changelog/2026/12/11/slack-skills-plugin
  - https://docs.slack.dev/changelog/2026/12/14/slack-cli
  - https://docs.slack.dev/changelog/2026/12/18/slack-cli
  - https://docs.slack.dev/changelog/2026/12/18/slack-skills-plugin
---

# Changelog 2026 (tools and SDKs)

Slack CLI, SDK, Bolt and Skills Plugin releases from 2026, with the breaking changes and behavior changes called out.

## Signature / Usage

Since CLI 4.1.0, `slack create` accepts a nested path, and `--name` changes only the display name.

```sh
$ slack create path/to/my-app --name "My App"
# Creates directory at ./path/to/my-app/ with manifest name "My App"
```

## Options / Props

### SDKs and Bolt

| Date | Release | Change | Impact | Source |
| --- | --- | --- | --- | --- |
| Oct 1 | Python SDK 3.45.0 | `ContainerBlock`, `raw_number` table cells, `agents.conversations.*` | Additive | [link](https://docs.slack.dev/changelog/2026/10/01/py-sdk) |
| Oct 1 | Java SDK 1.52.0 | `TaskCardBlock`, `UrlSourceElement`, `ContainerBlock`, `agents.conversations.*` | Additive | [link](https://docs.slack.dev/changelog/2026/10/01/java-sdk) |
| Sep 30 | Socket Mode 3.1.0, types 3.2.0, web-api 8.2.0 | New block types and `agents.conversations.*` | Default dispatcher pins HTTP/1.1; custom `ProxyAgent` needs `requestTls: { allowH2: false }` for the same | [link](https://docs.slack.dev/changelog/2026/09/30/node-sdk) |
| Jul 15 | Bolt for JS 5.0.0 | Native Fetch instead of axios | **Breaking**: Node 20+; `agent`, `clientTls` removed; `SocketModeReceiver` takes `dispatcher`; Workflow Steps from Apps removed; `respond()` returns `Response` | [link](https://docs.slack.dev/changelog/2026/07/15/bolt-js-release) |
| Jul 14 | Node SDK majors | cli-hooks 2, cli-test 4, logger 5, oauth 4, types 3, socket-mode 3, web-api 8, webhook 8 | **Breaking**: Node 20+; socket-mode, web-api, webhook need migration guides | [link](https://docs.slack.dev/changelog/2026/07/14/node-slack-sdk-release) |
| Jun 30 | Python SDK 3.43.0 | `ChatStream.ts`; `thread_ts` optional for suggested prompts | Use `ts` with `chat.update` if the server closes a stream | [link](https://docs.slack.dev/changelog/2026/06/30/py-slack-sdk) |
| Jun 3 | Java SDK 1.49.0 | `icon_emoji`, `icon_url`, `username`; upload `highlight_type` | Additive | [link](https://docs.slack.dev/changelog/2026/06/03/java-slack-sdk) |
| May 18 | Python SDK 3.42.0 | Same authorship and `highlight_type` args; card, carousel, alert blocks; `BlocksChunk` | Additive | [link](https://docs.slack.dev/changelog/2026/05/18/py-slack-sdk) |

### Slack CLI

| Date | Version | Change | Impact | Source |
| --- | --- | --- | --- | --- |
| Dec 18 | 4.17.0 | Send feedback with `slack feedback --message`; link apps without prompts | `--name`, `--no-prompt` of `feedback` deprecated (use `--force`); `init` no longer asks about existing apps; mismatched `--team` errors | [link](https://docs.slack.dev/changelog/2026/12/18/slack-cli) |
| Dec 14 | 4.16.0 | `trigger create --manifest-source`; fixes for expired tokens, manifest properties, self-update | Log tailing survives token expiry | [link](https://docs.slack.dev/changelog/2026/12/14/slack-cli) |
| Dec 7 | 4.15.0 | `sandbox signup`; `slack create .`; `app install --manifest-source` | **Behavior**: `slack api` exits 1 on `"ok": false`; `--app` errors without a bot token | [link](https://docs.slack.dev/changelog/2026/12/07/slack-cli) |
| Nov 13 | 4.14.0 | `docs get`; `--token -` reads stdin; `SLACK_USER_TOKEN` for hooks | `--force=false` now answers "no" | [link](https://docs.slack.dev/changelog/2026/11/13/slack-cli) |
| Nov 4 | 4.13.0 | CLI version in `slack skill` output; `--help` hint for coding agents | None for human users | [link](https://docs.slack.dev/changelog/2026/11/04/slack-cli) |
| Oct 30 | 4.12.0 | `slack skill`; `api --method GET` sends query parameters | Install/run stop for org apps lacking `"org_deploy_enabled": true` | [link](https://docs.slack.dev/changelog/2026/10/30/slack-cli) |
| Oct 22 | 4.11.0 | `sandbox create` emails a sign-in link unless `--password`; Go 1.27.3 | **Deadline**: local Deno 2.9.8+ required; hosted deploys use 2.9.8 | [link](https://docs.slack.dev/changelog/2026/10/22/slack-cli) |
| Oct 13 | 4.10.0 | `create --app` syncs the manifest; `sandboxes list` shows `Type: basic` | Output text change | [link](https://docs.slack.dev/changelog/2026/10/13/slack-cli) |
| Oct 2 | 4.9.0 | `app_level_token_rotation_enabled` manifest property; login-expiry fixes | Re-run `slack login` when refresh fails | [link](https://docs.slack.dev/changelog/2026/10/02/slack-cli) |
| Sep 15 | 4.8.0 | `manifest sync`; `--manifest-source`; `code_channels` manifest | Additive | [link](https://docs.slack.dev/changelog/2026/09/15/slack-cli) |
| Aug 31 | 4.7.0 | `app request`; custom app icons | Additive | [link](https://docs.slack.dev/changelog/2026/08/28/slack-cli) |
| Jul 30 | 4.6.0 | `manifest diff`; `blocks preview` | Additive | [link](https://docs.slack.dev/changelog/2026/07/30/slack-cli) |
| Jul 21 | 4.5.0 | `docs search --category`; clearer non-TTY prompt errors | Recovers from empty JSON state files | [link](https://docs.slack.dev/changelog/2026/07/21/slack-cli) |
| Jun 30 | 4.4.0 | `features.agent_view` manifest property | Needed for the Agent experience | [link](https://docs.slack.dev/changelog/2026/06/30/slack-cli) |
| Jun 18 | 4.3.0 | `create --app`; `external-auth add-secret` for all apps; `mcp_server` manifest fields | Additive | [link](https://docs.slack.dev/changelog/2026/06/18/slack-cli) |
| Jun 3 | 4.2.0 | `api --no-auth`; vertical Y/N prompts | No upgrade notices on `manifest` JSON output | [link](https://docs.slack.dev/changelog/2026/06/03/slack-cli) |
| May 19 | 4.1.0 | `slack api <method>`; `env init`; optional scopes; `SLACK_CLI_APP_ICON_PATH` | Display name keeps original form | [link](https://docs.slack.dev/changelog/2026/05/19/slack-cli) |
| Apr 10 | 4.0.0, 4.0.1 | `create agent`; `.env` loaded before hooks; `env set`/`unset`; `docs search`; live reload | Missing input fails fast in CI | [link](https://docs.slack.dev/changelog/2026/04/10/slack-cli) |
| Mar 19 | 3.15.0 | kebab-case project directories | Bolt JS/Python now default to local `manifest.json` (`manifest.source: "local"`) | [link](https://docs.slack.dev/changelog/2026/03/19/slack-cli) |
| Mar 5 | 3.14.0 | App name prompt; `.venv` setup; `create --subdir`; `docs --search` | Additive | [link](https://docs.slack.dev/changelog/2026/03/05/slack-cli) |
| Feb 19 | 3.13.0 | `create agent`; `--list`; login prompt when unauthenticated | `agent` argument now selects agent templates; use `--name` | [link](https://docs.slack.dev/changelog/2026/02/19/slack-cli) |
| Feb 5 | 3.12.0 | `pyproject.toml` support; live reload | `.slackignore` removed; Python hooks 0.3.0 and Node hooks 1.3.0 minimum for restarts | [link](https://docs.slack.dev/changelog/2026/02/05/slack-cli) |
| Jan 22 | 3.11.0 | Internal updates | None | [link](https://docs.slack.dev/changelog/2026/01/22/slack-cli) |

### Slack Skills Plugin

| Date | Version | Change | Impact | Source |
| --- | --- | --- | --- | --- |
| Dec 18 | 1.9.2 | Pending scheduled messages are not reported as unsent | Avoids duplicate sends | [link](https://docs.slack.dev/changelog/2026/12/18/slack-skills-plugin) |
| Dec 11 | 1.9.1 | Blank line after lists in composed messages | Formatting fix | [link](https://docs.slack.dev/changelog/2026/12/11/slack-skills-plugin) |
| Nov 27 | 1.9.0 | Antigravity CLI support (skills only); Deno test and deploy skills | Install script no longer runs unasked | [link](https://docs.slack.dev/changelog/2026/11/27/slack-skills-plugin) |
| Nov 17 | 1.8.0 | Docs via CLI; fewer secrets in chat | Token comes from `SLACK_BOT_TOKEN` / `SLACK_USER_TOKEN` | [link](https://docs.slack.dev/changelog/2026/11/17/slack-skills-plugin) |
| Nov 4 | 1.7.0 | Own Claude Code marketplace | Fixes cross-agent skill references | [link](https://docs.slack.dev/changelog/2026/11/04/slack-skills-plugin) |
| Jul 31 | Launch | Slack MCP and Skills Plugin for Claude Code and Cursor | New | [link](https://docs.slack.dev/changelog/2026/07/31/slack-skills-plugin) |

## Notes

- The CLI 4.7.0 page is dated August 31 although its URL says 08/28.

## Related

- [Changelog 2026 (platform)](./changelog-2026.md)
- [Changelog 2025](./changelog-2025.md)
