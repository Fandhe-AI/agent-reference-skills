---
source: https://dev.meta.ai/docs/muse-code/cloud-providers/azure
---

# Cloud Providers: Microsoft Azure

Muse Code can send its model requests to Muse models served from your own Microsoft Foundry resource on Microsoft Azure, instead of Meta Model API. Muse Code and the commands it runs stay on your computer. Model requests go to your resource, authenticated with your Azure sign-in and billed to your Azure subscription. [Use Muse models from your cloud provider](./cloud-providers.md) explains what runs where.

## Signature / Usage

### Prerequisites

Microsoft Azure serves Muse models through Microsoft Foundry (formerly Azure AI Foundry). Before you begin, you need:

- Muse Code 1.5.1 or later. Check with `muse --version`.
- An Azure subscription with a Microsoft Foundry resource.
- Permission to deploy models in that resource, and to grant roles on it or read its API key.
- The [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli), to sign in with Microsoft Entra ID.

### Deploy the models

In the [Microsoft Foundry portal](https://ai.azure.com/), open the model catalog and deploy each Muse model you want to use. Microsoft's guide to [deploying Microsoft Foundry Models in the Foundry portal](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) has the steps.

The model catalog states the terms for these models: the [Meta Model API Terms of Service](https://dev.meta.ai/legal/terms-of-service) and the [Microsoft Hosted Platform Amendment](https://dev.meta.ai/legal/microsoft-hosted-platform-amendment). Each model's catalog page also links its pricing: [Muse Spark 1.3](https://aka.ms/meta-spark-1-3/pricing), [Muse Wonder](https://aka.ms/meta-wonder-1-0/pricing) and [Muse Ember 1.1](https://aka.ms/meta-ember-1-1/pricing).

Name each deployment exactly as its model ID, such as `muse-spark-1.3`. Muse Code sends the model ID as the deployment name, and it uses the same ID to recognize the model.

### Find the resource name

On a deployment's detail page in the Foundry portal, find the resource's endpoint, `https://<RESOURCE>.services.ai.azure.com`. Its first part is the resource name. Replace `<RESOURCE>` with it in the settings file.

### Sign in to Azure

Muse Code authenticates to Azure with a Microsoft Entra ID token. Sign in once with the Azure CLI:

```bash
az login
```

Check that you can get a token:

```bash
az account get-access-token --resource https://cognitiveservices.azure.com --query accessToken -o tsv
```

The settings file runs this command to get each token. Any command that prints an Entra ID token for the scope `https://cognitiveservices.azure.com/.default` works, so you can use other credential sources, such as a managed identity or workload identity federation.

### Grant access

Grant the account your token belongs to, your user account or a service principal, the Cognitive Services OpenAI User role on the Foundry resource. In the Azure portal, open the resource and use **Access control (IAM)**, or use the Azure CLI:

```bash
az role assignment create \
  --assignee "<EMAIL_OR_OBJECT_ID>" \
  --role "Cognitive Services OpenAI User" \
  --scope "<RESOURCE_ID>"
```

`<RESOURCE_ID>` is the resource ID that the **Properties** page of the resource shows. The role lets the account call the deployed models, and nothing more.

### Use an API key instead

If the resource allows keys, Muse Code can authenticate with a key of the resource instead of an Entra ID token. Find the key on the deployment's detail page, and store it where a command can print it. For example, set the `AZURE_FOUNDRY_API_KEY` environment variable in the shell where you start Muse Code, from the place where you keep the key, such as your secret manager's command-line tool:

```bash
export AZURE_FOUNDRY_API_KEY="$(<COMMAND_THAT_PRINTS_YOUR_KEY>)"
```

Then, in the settings file, replace the `bearer_command` line with:

```json
"bearer_command": ["sh", "-c", "printf %s \"$AZURE_FOUNDRY_API_KEY\""]
```

> **Warning**: Commands the agent runs can read environment variables. Use a secret manager directly when you want to keep the key from the agent. Commands that the agent runs inherit the environment of Muse Code, so they can read `AZURE_FOUNDRY_API_KEY`. To prevent that, leave the variable unset and set `bearer_command` in the settings file to a command that prints the key from your secret manager.

### Create the settings file

Put the settings in a directory of their own, `~/.config/muse-azure`, not in your normal `~/.config/muse/settings.json`. Keep the session data apart too, in `~/.local/share/muse-azure`. [Use a separate directory](./cloud-providers.md) explains why, and what of your normal setup doesn't apply there.

Create `~/.config/muse-azure/muse/settings.json`, replacing `<RESOURCE>` with your resource name:

```json
{
  "schema_version": 1,
  "provider": "meta",
  "model": "muse-spark-1.3",
  "endpoint_transport": {
    "base_url": "https://<RESOURCE>.services.ai.azure.com/openai/v1",
    "auth": "command",
    "bearer_command": ["az", "account", "get-access-token",
      "--resource", "https://cognitiveservices.azure.com",
      "--query", "accessToken", "-o", "tsv"]
  },
  "model_catalog": [
    {
      "provider_id": "meta",
      "profile_id": "muse",
      "model_id": "muse-spark-1.3",
      "context_limit": 1007997,
      "is_default": true,
      "display_label": "Muse Spark 1.3 (Azure)"
    },
    {
      "provider_id": "meta",
      "profile_id": "muse",
      "model_id": "muse-wonder-1.0",
      "context_limit": 1007997,
      "display_label": "Muse Wonder (Azure)"
    },
    {
      "provider_id": "meta",
      "profile_id": "muse",
      "model_id": "muse-ember-1.1",
      "context_limit": 1007997,
      "display_label": "Muse Ember 1.1 (Azure)",
      "reasoning_effort_variants": [
        { "tier": "minimal" }, { "tier": "low" }, { "tier": "medium" },
        { "tier": "high" }, { "tier": "xhigh" }, { "tier": "max" }
      ]
    }
  ]
}
```

On Azure, `model_id` is also the deployment name. [The settings fields](./cloud-providers.md) explains each field.

### Run Muse Code

Start a session with both directories set:

```bash
XDG_CONFIG_HOME="$HOME/.config/muse-azure" XDG_DATA_HOME="$HOME/.local/share/muse-azure" muse
```

Muse Code doesn't ask you to sign in to Meta. The session starts on the model your settings file sets.

A shell alias saves typing the directories each time:

```bash
alias muse-azure='XDG_CONFIG_HOME="$HOME/.config/muse-azure" XDG_DATA_HOME="$HOME/.local/share/muse-azure" muse'
```

Then run `muse-azure` for an Azure session, and `muse` as before for a session on Meta Model API.

To check the setup without opening a session, run one headless prompt:

```bash
muse-azure exec "Reply with the single word: pong"
```

The model replies `pong`.

## Options / Props

These Muse models are served on Azure:

| Model | Model ID and deployment name | Reasoning effort |
| --- | --- | --- |
| [Muse Spark](https://dev.meta.ai/docs/models#muse-spark) 1.3 | `muse-spark-1.3` | Up to `xhigh`. Starts at `high`. |
| [Muse Wonder](https://dev.meta.ai/docs/models#muse-wonder) | `muse-wonder-1.0` | Up to `xhigh`. Starts at `high`. |
| [Muse Ember](https://dev.meta.ai/docs/models#muse-ember) 1.1 | `muse-ember-1.1` | Up to `max`. Starts at `max`. |

`max` is the slowest and most costly effort. To start Muse Ember lower, set `reasoning_effort` in the settings file, such as `"reasoning_effort": "high"`, or change it in a session with `/effort`.

| Environment variable | Description |
| --- | --- |
| `AZURE_FOUNDRY_API_KEY` | Key of the Foundry resource, read by the `bearer_command` of the API key example. Commands that the agent runs can read it too. |

The settings fields and the other environment variables are explained in [Cloud Providers](./cloud-providers.md).

## Notes

- The official commands are for a POSIX shell. The page gives no PowerShell form.
- The page names `reasoning_effort` as a settings key but its full example doesn't include it, so its place in the JSON is not shown.
- `profile_id` is `muse` on Azure and `tbh` on Google Cloud. Keep the value each page shows.
- The page requires Muse Code 1.5.1 or later. The changelog has no 1.5.1 entry; it goes from 1.5.0 to 1.5.5.
- Source: https://dev.meta.ai/docs/muse-code/changelog (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/cloud-providers/azure (retrieved 2026-12-24)

### Differences from a Meta session

- **Azure bills your subscription** at the pricing that each model's catalog page links. Muse Code shows token counts but no cost, and [Muse Code subscriptions](./subscriptions.md) don't apply.
- **The credential is an Entra ID token, or your API key.** An Entra ID token can expire before the next scheduled run of `bearer_command`; Azure then answers `401`, and Muse Code gets a new token. An API key doesn't expire, so each run prints the same key until you change it.
- **The conversation keeps its saved reasoning.** Muse Code sends the saved reasoning with each request, including after you change model with `/models` and when you resume a conversation.

[Compare with a Meta session](./cloud-providers.md) lists the differences that both providers share, such as web search.

### Troubleshooting

Set `MUSE_TRANSPORT_TRACE=1` to [print raw provider requests and responses](../configuration/launch-flags.md), with credentials scrubbed.

| Symptom | Fix |
| --- | --- |
| `endpoint_transport.bearer_command failed (exit status: 1); run it in a shell to see why` | The Azure CLI has no signed-in account. Run `az login`, and send the request again. |
| ``still unauthorized after a token refresh; run `muse login` again`` | Azure refused the credential. The advice to run `muse login` is for a Meta sign-in and doesn't apply here. With an Entra ID token, check that your account has the Cognitive Services OpenAI User role on the resource in `base_url`. With an API key, check that the command prints a key of that resource. |
| `endpoint_transport.bearer_command printed nothing; it must print only the token` | With the API key example, `AZURE_FOUNDRY_API_KEY` isn't set in the shell where you started Muse Code. Set it, and send the request again. |
| ``model `muse-spark-1.3` does not exist or you lack access`` | The resource has no deployment with that name, or `base_url` doesn't end with `/openai/v1`. Check the deployment names in the Foundry portal, and check `base_url`. |
| `transport error: error sending request for url (https://<RESOURCE>.services.ai.azure.com/openai/v1/responses)` | Muse Code can't reach that host. Check the resource name in `base_url`. Muse Code retries for about nine minutes before the turn fails, so stop the turn first. |
| `Unsupported value: 'max' is not supported with the 'muse-spark-1.3-1' model` | Muse Spark 1.3 accepts efforts up to `xhigh`. Choose a lower effort with `/effort`. |
| A turn on Muse Wonder retries for about four minutes, then fails with `stream protocol error: There was an issue with your request. Please check your inputs and try again` | Check the effort. Muse Wonder accepts efforts up to `xhigh`, and Azure answers `max` with this error. Choose a lower effort with `/effort`. |
| `dropping config catalog row "muse-spark-1.3" — profile does not match session`, then `failed to fetch model catalog: API error 404: Resource not found` | Muse Code doesn't accept the `profile_id` of the row. Keep `profile_id` as the settings file shows it, and check that `muse --version` is 1.5.1 or later. |
| `muse --version` shows a version before 1.5.1 | Update Muse Code. Those versions run on Azure with no error, but they leave the model's saved reasoning out of later requests. |
| A turn waits a long time, then fails | `bearer_command` may be stalling, for example while waiting for a sign-in. Muse Code stops it after 60 seconds and retries the request, which runs it again, so a command that always stalls holds the request for about 14 minutes. Stop the turn, and run the command yourself to see where it stalls. |
| `-c endpoint_transport.<field>: refusing run: the user settings file's auth = "command" block owns endpoint_transport` | Change `endpoint_transport` in the settings file instead of with `-c`. |
| `refusing to send a credential to ...: it is bound to ...` | Muse Code sends the token only to the `base_url` host, and it stopped a request to another host. Check that `base_url` matches the endpoint in the settings file above. |
| `gh` says you aren't logged in, or `git` loses settings you keep in `~/.config/git`, inside a session | Commands that the agent runs inherit `XDG_CONFIG_HOME` and `XDG_DATA_HOME`, so they look for their configuration in `~/.config/muse-azure`. Link the directories they need, such as `ln -s ~/.config/gh ~/.config/muse-azure/gh` and `ln -s ~/.config/git ~/.config/muse-azure/git`. |

## Related

- [Cloud Providers](./cloud-providers.md)
- [Google Cloud](./cloud-providers-gcp.md)
- [Data sent to Meta](../configuration/data-sent-to-meta.md)
- [Permissions overview](../configuration/permissions-overview.md)
