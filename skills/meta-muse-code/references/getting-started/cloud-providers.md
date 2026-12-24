---
source: https://dev.meta.ai/docs/muse-code/cloud-providers
---

# Cloud Providers

Muse Code runs on your computer. By default, it sends its model requests to Meta Model API. You can send them instead to Muse models served from your own cloud account: a Google Cloud project, or a Microsoft Foundry resource on Microsoft Azure. Muse Code and the commands it runs stay on your computer. Model requests, including the file contents the agent reads, go to your cloud account, authenticated with your cloud provider's credentials and billed by your cloud provider.

## Signature / Usage

Create the provider's settings file in a directory of its own, then start Muse Code with both directories set. Snippet taken from https://dev.meta.ai/docs/muse-code/cloud-providers/gcp:

```bash
XDG_CONFIG_HOME="$HOME/.config/muse-gcp" XDG_DATA_HOME="$HOME/.local/share/muse-gcp" muse
```

The setup steps, the full settings file and troubleshooting are on the provider pages:

- [Google Cloud](./cloud-providers-gcp.md): Muse models in your Google Cloud project, through Agent Platform (formerly Vertex AI), with your `gcloud` sign-in. Needs Muse Code 1.4.28 or later.
- [Microsoft Azure](./cloud-providers-azure.md): Muse models in your Microsoft Foundry resource, with your Microsoft Entra ID sign-in or an API key. Needs Muse Code 1.5.1 or later.

### What runs where

|  | Default | With your cloud provider |
| --- | --- | --- |
| Muse Code and the commands it runs | Your computer | Your computer |
| Model requests: your prompts, plus the file contents and command output the agent reads | Meta Model API | Your Google Cloud project or your Azure resource |
| Credentials | Meta sign-in or API key | Your Google Cloud credentials, or your Azure sign-in (Microsoft Entra ID) or API key |
| Billing | Muse Code pay-as-you-go or subscription | Your Google Cloud or Azure bill |
| Web search | Meta | Doesn't work: the model fetches pages instead |
| Web fetch | Your computer | Your computer |

### How it works

Muse Code uses its usual Meta provider and sends that provider's requests to your cloud provider's endpoint. A settings file in a directory of its own sets the endpoint, a command that prints your credential, and the models the endpoint serves. You select that directory, and a separate directory for session data, when you start Muse Code.

### Use a separate directory

Don't put these settings in your normal `~/.config/muse/settings.json`, for two reasons:

- **`base_url` redirects every model request.** A session that reads it can't use Meta Model API.
- **A `model_catalog` row replaces Muse Code's entry for that model ID.** In your normal settings, the rows would replace each model's reasoning-effort levels, output limit, description and price in your Meta sessions.

Muse Code reads `settings.json` from `$XDG_CONFIG_HOME/muse/`, where `XDG_CONFIG_HOME` defaults to `~/.config`. It keeps sessions and other data in `$XDG_DATA_HOME/muse/`, where `XDG_DATA_HOME` defaults to `~/.local/share`. Set both when you start Muse Code to give your cloud provider directories of its own. The provider pages use `~/.config/muse-gcp` and `~/.local/share/muse-gcp` for Google Cloud, and `~/.config/muse-azure` and `~/.local/share/muse-azure` for Azure.

Most of your normal setup doesn't apply in the new directories:

- **Settings** such as [MCP servers](../extending/mcp-servers.md), hooks and permission profiles. Copy over what you need.
- **Data controls.** [Telemetry and feedback reports](../configuration/data-sent-to-meta.md) are on until you set `telemetry.enabled` and `tui.feedback_enabled` to `false` in this file. You can't turn them off in `/settings`.
- **Your user agents and skills** in the `agents` and `skills` directories.
- **Workspace trust.** Muse Code asks again whether to [trust each workspace](../configuration/trust-scopes.md).
- **Sessions.** Sessions on your cloud provider appear only in the `/resume` list of a session that uses the same data directory.
- **Plugins** you installed in your normal setup.
- **Feature settings from Meta.** Muse Code uses its built-in defaults instead.

If you set only `XDG_CONFIG_HOME`, your cloud provider sessions appear in your normal `/resume` list, and `/models` can show models that your cloud provider doesn't serve.

## Options / Props

Both settings files use the same fields:

- **`schema_version`**: must be `1`, as in every [Muse Code settings file](../configuration/settings-file.md).
- **`provider`**: `"meta"`, the provider whose requests go to `base_url`.
- **`model`**: the model a session starts on. When you choose a model in `/models`, Muse Code saves it here, so new sessions start on the model you chose last. To start on another model for one run, pass `--model`.
- **`base_url`**: your cloud provider's endpoint. On Google Cloud, it's your project's endpoint on the `global` location, and it ends at `/v1`. On Azure, it's your resource's endpoint, and it ends at `/openai/v1`. Muse Code adds `/responses`.
- **`auth`**: `"command"` tells Muse Code to get its credential by running `bearer_command`.
- **`bearer_command`**: the command and its arguments, as a list. Muse Code runs it without a shell, so to use pipes, `&&` or an environment variable, start a shell yourself (`["sh", "-c", "..."]`) or run a script. The [Azure API key example](./cloud-providers-azure.md) starts a shell to read `AZURE_FOUNDRY_API_KEY`.
- **`model_catalog`**: one row for each model, because your cloud provider doesn't serve the model list Muse Code reads from Meta Model API. Keep `provider_id`, `profile_id` and `context_limit` as shown in the example for your provider. On Azure, `model_id` is also the deployment name. `context_limit` is the limit Muse Code assumes for a Muse model it has no other details for. A row without `reasoning_effort_variants` offers efforts up to `xhigh`, and the Muse Ember rows list them to add `max`. `is_default` marks the default model. Change `display_label` to rename a model in `/models`, and remove the row of a model you haven't enabled or deployed.

Muse Code also saves other choices to the settings file, such as the reasoning effort you choose for each model in `/models`.

Two more keys are named on the official pages but are not in the example files:

- **`bearer_refresh_secs`**: how often Muse Code runs `bearer_command` again, in seconds. The default is `3000`.
- **`reasoning_effort`**: the effort to start at, such as `"reasoning_effort": "high"` to start Muse Ember lower than `max`.

Environment variables:

| Variable | Description |
| --- | --- |
| `XDG_CONFIG_HOME` | Muse Code reads `settings.json` from `$XDG_CONFIG_HOME/muse/`. Defaults to `~/.config`. |
| `XDG_DATA_HOME` | Muse Code keeps sessions and other data in `$XDG_DATA_HOME/muse/`. Defaults to `~/.local/share`. |
| `MUSE_TRANSPORT_TRACE` | Set to `1` to print raw provider requests and responses, with credentials scrubbed. |

Only your own settings file can set up the token command, so each developer creates this file for themselves:

- **Enterprise-managed configuration** can't set `auth` to `"command"`, `bearer_command` or `bearer_refresh_secs`. Muse Code ignores them there, and refuses a `base_url` from enterprise-managed configuration.
- **A `-c` override** that adds or changes them is refused.
- **While your settings file sets `auth` to `"command"`,** Muse Code refuses any `-c` override under `endpoint_transport`, such as `base_url`.

## Notes

- The official pages name `bearer_refresh_secs` and `reasoning_effort` without a full example, so their place in the JSON is not shown.
- Source: https://dev.meta.ai/docs/muse-code/cloud-providers (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/cloud-providers/gcp (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/cloud-providers/azure (retrieved 2026-12-24)

### How credentials work

On Azure, the credential that the command prints is an Entra ID token, or your API key. Muse Code handles it in the same way as a Google Cloud access token.

- **Muse Code keeps the token in memory.** It never writes the token to disk.
- **It refreshes the token on a schedule.** Muse Code runs `bearer_command` again every `bearer_refresh_secs` seconds (default `3000`, within the one-hour lifetime of a Google Cloud access token) and once more after a `401` response. Concurrent requests share one run. An Entra ID token can expire before the next scheduled run; Azure then answers `401`, and Muse Code gets a new token. An Azure API key doesn't expire, so each run prints the same key until you change it.
- **It sends the token only to the `base_url` host.** No Meta credential is sent there, and a failing command never falls back to a Meta API key. A session on your cloud provider needs no Meta sign-in or `META_API_KEY`.
- **The command runs in your environment, minus provider credentials.** Muse Code uses the environment it started with, without the variables that hold provider API keys, such as `META_API_KEY`. The rest stays, so `gcloud` and `az` find their configuration and your `PATH`, and the Azure API key example finds `AZURE_FOUNDRY_API_KEY`.
- **The command must print one token.** Muse Code closes its input and discards its error output. The output must be a single token of printable ASCII characters, with no spaces inside it and at most 16 KiB long. Muse Code trims whitespace around it.
- **A command that fails affects only the model request.** If the command fails, prints something other than a token, or doesn't finish within 60 seconds, the request fails or is retried, and slash commands, settings and session browsing keep working. Fix the command and send the request again. You don't need to restart Muse Code.

### Differences from a Meta session

A session on your cloud provider differs from a Meta session in a few ways:

- **Your cloud provider bills you.** Google Cloud bills your project at [Agent Platform pricing](https://cloud.google.com/vertex-ai/pricing), and Azure bills your subscription at the [pricing that each model's catalog page links](./cloud-providers-azure.md). Muse Code pay-as-you-go billing and [Muse Code subscriptions](./subscriptions.md) don't apply, and neither do features that need a subscription, such as [3D asset creation](../usage/3d-asset-creation.md).
- **Muse Code shows token counts but no cost.** `/usage` and `/status` show the session's tokens. One request can use several model calls, such as background checks, and your cloud account pays for all of them. Track cost in your cloud provider's billing reports.
- **Your cloud provider sets your quotas.** To raise a quota, request it from Google Cloud or Azure.
- **Web search doesn't work.** Your cloud provider doesn't serve Muse Code's web search, so each search fails with `HTTP 404`, and the model then fetches pages with web fetch, which runs from your computer. Leave web search on: turning it off also turns off web fetch.

## Related

- [Google Cloud](./cloud-providers-gcp.md)
- [Microsoft Azure](./cloud-providers-azure.md)
- [Authentication](./authentication.md)
- [Settings file](../configuration/settings-file.md)
- [Data sent to Meta](../configuration/data-sent-to-meta.md)
