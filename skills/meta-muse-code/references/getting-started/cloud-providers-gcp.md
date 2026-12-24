---
source: https://dev.meta.ai/docs/muse-code/cloud-providers/gcp
---

# Cloud Providers: Google Cloud

Muse Code can send its model requests to Muse models served from your own Google Cloud project, instead of Meta Model API. Muse Code and the commands it runs stay on your computer. Model requests go to your project, authenticated with your Google Cloud credentials and billed to your project. [Use Muse models from your cloud provider](./cloud-providers.md) explains what runs where.

## Signature / Usage

### Prerequisites

Google Cloud serves Muse models through Agent Platform (formerly Vertex AI). The IAM role and the console use the Vertex AI name. Before you begin, you need:

- Muse Code 1.4.28 or later. Check with `muse --version`.
- A Google Cloud project with billing enabled.
- The Google Cloud CLI, `gcloud`.

> **Use a dedicated project.** A Google Cloud project used only for Muse Code keeps its costs and access separate from your other workloads.

### Sign in to Google Cloud

Sign in once with the Google Cloud CLI:

```bash
gcloud auth login
```

Check that you can get a token:

```bash
gcloud auth print-access-token
```

The setup commands below use this sign-in, and the settings file runs this command to get each token. Any command that prints an access token with the `cloud-platform` scope works, so you can use other credential sources, such as Application Default Credentials (`gcloud auth application-default print-access-token`), workload identity federation or the Compute Engine metadata server.

### Enable the API and the models

Enable the Agent Platform API in your project. Replace `<PROJECT_ID>` with your project ID here and in the settings file:

```bash
gcloud config set project <PROJECT_ID>
gcloud services enable aiplatform.googleapis.com
```

Then open [Model Garden in the Google Cloud console](https://console.cloud.google.com/vertex-ai/model-garden) and enable each Muse model you want to use in that project. Muse Spark 1.3 is a Preview partner model there.

### Grant access

Grant the account your token belongs to, your user account or a service account, a role that includes the `aiplatform.endpoints.predict` permission, such as Vertex AI User (`roles/aiplatform.user`):

```bash
gcloud projects add-iam-policy-binding <PROJECT_ID> \
  --member="user:<EMAIL>" \
  --role="roles/aiplatform.user"
```

For a service account, use `--member="serviceAccount:<EMAIL>"`. For narrower access, create a custom role with only `aiplatform.endpoints.predict`.

Three organization controls can block access when the role is in place: the `vertexai.allowedModels` organization policy, restrictions on the `global` location, and VPC Service Controls.

### Create the settings file

Put the settings in a directory of their own, `~/.config/muse-gcp`, not in your normal `~/.config/muse/settings.json`. Keep the session data apart too, in `~/.local/share/muse-gcp`. [Use a separate directory](./cloud-providers.md) explains why, and what of your normal setup doesn't apply there.

Create `~/.config/muse-gcp/muse/settings.json`, replacing `<PROJECT_ID>`:

```json
{
  "schema_version": 1,
  "provider": "meta",
  "model": "muse-spark-1.3",
  "endpoint_transport": {
    "base_url": "https://aiplatform.googleapis.com/v1/projects/<PROJECT_ID>/locations/global/publishers/meta/v1",
    "auth": "command",
    "bearer_command": ["gcloud", "auth", "print-access-token"]
  },
  "model_catalog": [
    {
      "provider_id": "meta",
      "profile_id": "tbh",
      "model_id": "muse-spark-1.3",
      "context_limit": 1007997,
      "is_default": true,
      "display_label": "Muse Spark 1.3 (Google Cloud)"
    },
    {
      "provider_id": "meta",
      "profile_id": "tbh",
      "model_id": "muse-wonder-1.0",
      "context_limit": 1007997,
      "display_label": "Muse Wonder (Google Cloud)"
    },
    {
      "provider_id": "meta",
      "profile_id": "tbh",
      "model_id": "muse-ember-1.0",
      "context_limit": 1007997,
      "display_label": "Muse Ember (Google Cloud)",
      "reasoning_effort_variants": [
        { "tier": "minimal" }, { "tier": "low" }, { "tier": "medium" },
        { "tier": "high" }, { "tier": "xhigh" }, { "tier": "max" }
      ]
    },
    {
      "provider_id": "meta",
      "profile_id": "tbh",
      "model_id": "muse-ember-1.1",
      "context_limit": 1007997,
      "display_label": "Muse Ember 1.1 (Google Cloud)",
      "reasoning_effort_variants": [
        { "tier": "minimal" }, { "tier": "low" }, { "tier": "medium" },
        { "tier": "high" }, { "tier": "xhigh" }, { "tier": "max" }
      ]
    }
  ]
}
```

[The settings fields](./cloud-providers.md) explains each field.

### Run Muse Code

Start a session with both directories set:

```bash
XDG_CONFIG_HOME="$HOME/.config/muse-gcp" XDG_DATA_HOME="$HOME/.local/share/muse-gcp" muse
```

Muse Code doesn't ask you to sign in to Meta. The session starts on the model your settings file sets.

A shell alias saves typing the directories each time:

```bash
alias muse-gcp='XDG_CONFIG_HOME="$HOME/.config/muse-gcp" XDG_DATA_HOME="$HOME/.local/share/muse-gcp" muse'
```

Then run `muse-gcp` for a Google Cloud session, and `muse` as before for a session on Meta Model API.

To check the setup without opening a session, run one headless prompt:

```bash
muse-gcp exec "Reply with the single word: pong"
```

The model replies `pong`.

## Options / Props

These Muse models are served on Google Cloud:

| Model | Model ID | Reasoning effort |
| --- | --- | --- |
| [Muse Spark](https://dev.meta.ai/docs/models#muse-spark) 1.3 | `muse-spark-1.3` | Up to `xhigh`. Starts at `high`. |
| [Muse Wonder](https://dev.meta.ai/docs/models#muse-wonder) | `muse-wonder-1.0` | Up to `xhigh`. Starts at `high`. |
| [Muse Ember](https://dev.meta.ai/docs/models#muse-ember) | `muse-ember-1.0` | Up to `max`. Starts at `max`. |
| [Muse Ember](https://dev.meta.ai/docs/models#muse-ember) 1.1 | `muse-ember-1.1` | Up to `max`. Starts at `max`. |

`max` is the slowest and most costly effort. To start Muse Ember lower, set `reasoning_effort` in the settings file, such as `"reasoning_effort": "high"`, or change it in a session with `/effort`.

Muse Code's default model, `muse-spark-1.2`, isn't served on Google Cloud, so the settings file sets a default from this table.

The settings fields and the environment variables are explained in [Cloud Providers](./cloud-providers.md).

## Notes

- The official commands are for a POSIX shell. The page gives no PowerShell form.
- The page names `reasoning_effort` as a settings key but its full example doesn't include it, so its place in the JSON is not shown.
- `profile_id` is `tbh` on Google Cloud and `muse` on Azure. Keep the value each page shows.
- Source: https://dev.meta.ai/docs/muse-code/cloud-providers/gcp (retrieved 2026-12-24)

### Differences from a Meta session

- **Google Cloud bills your project** at [Agent Platform pricing](https://cloud.google.com/vertex-ai/pricing). Muse Code shows token counts but no cost, and [Muse Code subscriptions](./subscriptions.md) don't apply.
- **The access token lasts one hour.** Muse Code runs `bearer_command` again every 3000 seconds and after a `401`, so a session continues without a new sign-in.
- **The model doesn't see reasoning from another model, or from long ago.** Google Cloud accepts the saved reasoning in a conversation only from the model that produced it, and only for a limited time. When you change model with `/models`, or continue an old conversation, Muse Code sends the conversation without that reasoning. The messages, tool calls and tool results stay.

[Compare with a Meta session](./cloud-providers.md) lists the differences that both providers share, such as web search.

### Troubleshooting

Set `MUSE_TRANSPORT_TRACE=1` to [print raw provider requests and responses](../configuration/launch-flags.md), with credentials scrubbed.

| Symptom | Fix |
| --- | --- |
| `API error 403: Permission 'aiplatform.endpoints.predict' denied on resource ...` | Grant the role to the account your token belongs to, and enable the model in Model Garden for the project in `base_url`. If both are in place, ask your administrator about the organization policy and VPC Service Controls. |
| `API error 403: ... Permission denied on resource project <PROJECT_ID>` | The project ID in `base_url` is wrong, or your account can't access that project. Check the ID with `gcloud projects list`. |
| An error after a `401` tells you to run `muse login` | That advice is for a Meta sign-in and doesn't apply here. Check the account and project that `gcloud` uses, with `gcloud auth list` and `gcloud config get project`. |
| Muse Code rejects `"auth": "command"` when it reads the settings file | Check `muse --version`, and update to 1.4.28 or later. |
| `endpoint_transport.bearer_command failed (...); run it in a shell to see why` | Run `bearer_command` yourself in a terminal: Muse Code discards its error output. If your credentials have expired, run `gcloud auth login` again. |
| `endpoint_transport.bearer_command printed ...; it must print only the token` | Run the command yourself and check that it prints one token and nothing else. |
| A turn waits a long time, then fails | `bearer_command` may be stalling, for example while waiting for a sign-in. Muse Code stops it after 60 seconds and retries the request, which runs it again, so a command that always stalls holds the request for about 14 minutes. Stop the turn, and run the command yourself to see where it stalls. |
| `reasoning_effort 'max' is not supported for this model` | Muse Spark 1.3 and Muse Wonder accept efforts up to `xhigh`. Choose a lower effort with `/effort`. |
| `The request contains invalid encrypted reasoning` | Your Muse Code version can't recover when Google Cloud refuses earlier reasoning. Update Muse Code, or start a new conversation with `/new`. |
| `-c endpoint_transport.<field>: refusing run: the user settings file's auth = "command" block owns endpoint_transport` | Change `endpoint_transport` in the settings file instead of with `-c`. |
| `refusing to send a credential to ...: it is bound to ...` | Muse Code sends the token only to the `base_url` host, and it stopped a request to another host. Check that `base_url` matches the endpoint in the settings file above. |
| `gh` says you aren't logged in, or `git` loses settings you keep in `~/.config/git`, inside a session | Commands that the agent runs inherit `XDG_CONFIG_HOME` and `XDG_DATA_HOME`, so they look for their configuration in `~/.config/muse-gcp`. Link the directories they need, such as `ln -s ~/.config/gh ~/.config/muse-gcp/gh` and `ln -s ~/.config/git ~/.config/muse-gcp/git`. |

## Related

- [Cloud Providers](./cloud-providers.md)
- [Microsoft Azure](./cloud-providers-azure.md)
- [Data sent to Meta](../configuration/data-sent-to-meta.md)
- [Permissions overview](../configuration/permissions-overview.md)
