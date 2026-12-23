<!-- source: https://code.claude.com/docs/en/microsoft-foundry.md / last verified: 2026-12-23 -->

# Claude Code on Microsoft Foundry

Configure Claude Code to run through Microsoft Foundry: Azure resource provisioning, three authentication options, environment-variable setup, and model deployment pinning.

## Signature / Usage

```bash
# Provision a Claude resource + deployments in the Microsoft Foundry portal first
# (Opus/Sonnet/Haiku deployments, choosing a hosting option: Azure or Anthropic infra)

# Option A: API key
export ANTHROPIC_FOUNDRY_API_KEY=your-azure-api-key

# Option B: Microsoft Entra ID (default credential chain, e.g. `az login`)
# no env var needed when neither API key nor bearer token is set

# Option C: Bearer token
export ANTHROPIC_FOUNDRY_AUTH_TOKEN=your-entra-access-token

# Enable + configure
export CLAUDE_CODE_USE_FOUNDRY=1
export ANTHROPIC_FOUNDRY_RESOURCE={resource}
# export ANTHROPIC_FOUNDRY_BASE_URL=https://{resource}.services.ai.azure.com/anthropic

# Pin deployment names to model aliases
export ANTHROPIC_DEFAULT_OPUS_MODEL='claude-opus-4-8'
export ANTHROPIC_DEFAULT_SONNET_MODEL='claude-sonnet-5'
export ANTHROPIC_DEFAULT_HAIKU_MODEL='claude-haiku-4-5'
```

```json
{
  "modelOverrides": {
    "claude-opus-4-8": "team-opus-prod"
  }
}
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `CLAUDE_CODE_USE_FOUNDRY` | env | Enables the Microsoft Foundry integration |
| `ANTHROPIC_FOUNDRY_RESOURCE` | env | Azure resource name alone (e.g. `my-resource`); builds the endpoint URL. A URL or host name is refused when you send a message; an incorrect name causes repeated connection failures. |
| `ANTHROPIC_FOUNDRY_BASE_URL` | env | Full base URL override instead of `ANTHROPIC_FOUNDRY_RESOURCE` |
| `ANTHROPIC_FOUNDRY_API_KEY` | env | API key from the portal's Endpoints and keys section |
| `ANTHROPIC_FOUNDRY_AUTH_TOKEN` | env | Entra ID bearer token sent on every request as `Authorization: Bearer`; takes precedence over API key and default credential chain |
| `ANTHROPIC_DEFAULT_OPUS_MODEL` / `_SONNET_MODEL` / `_HAIKU_MODEL` | env | Set to the Azure deployment name created for that model |
| `modelOverrides` | settings | Maps a model ID to your deployment name so Claude Code can tell which model it serves (1M window detection) |
| `CLAUDE_CODE_DISABLE_1M_CONTEXT` | env | `1` keeps a 200K window |

## Notes

- Pin model deployment names for every deployment, and select a specific model version rather than "auto-update to latest" when creating Azure deployments. When the default is unavailable, Claude Code switches to an older model or the request fails.
- Built-in defaults: the `opus` alias resolves to Opus 5.6, `sonnet` to Sonnet 5.6, `haiku` to Haiku 4.5, and the default model on Microsoft Foundry is Sonnet 5.6. Deploy `claude-sonnet-5-6`, or set `ANTHROPIC_DEFAULT_SONNET_MODEL` to a model you have deployed. When the resource has no deployment for the default, Claude Code switches to an older model (`Switched to <fallback> because <model> is not available`) or the request fails.
- Authentication: with Entra ID, leave `ANTHROPIC_FOUNDRY_API_KEY` and `ANTHROPIC_FOUNDRY_AUTH_TOKEN` unset; Claude Code then uses the Azure SDK default credential chain (e.g. `az login`).
- RBAC for Entra ID or its bearer tokens: assign `Foundry User` (previously named `Azure AI User`) or `Cognitive Services User` on the Foundry resource.
- No interactive setup wizard exists (unlike Bedrock/Vertex); environment variables are the only configuration path. Verify with `/status` (`API provider` shows `Microsoft Foundry` plus the resource name or base URL).
- `/logout` is unavailable; prompt caching is automatic (`ENABLE_PROMPT_CACHING_1H=1` for 1-hour TTL, billed higher).
- Background tasks (e.g. session titles) default to the primary model rather than Haiku, since not every account has a Haiku deployment; set `ANTHROPIC_DEFAULT_HAIKU_MODEL` to use Haiku.
- 1M token context: when Claude Code can tell which model a deployment serves, Fable models, Sonnet 5+, Haiku 5.5, and Opus 4.7+ run with 1M by default (`CLAUDE_CODE_DISABLE_1M_CONTEXT=1` keeps 200K). It reads the model from the deployment name, so name deployments with the model ID (e.g. `claude-opus-4-8`) or map them with `modelOverrides`; when Claude Code cannot match a deployment name to a model it assumes a 1M window, so set the real window if the deployed model accepts less (before v2.1.323 it assumed 200K). Opus 4.6 and Sonnet 4.6 need `[1m]` appended to the deployment name in `ANTHROPIC_DEFAULT_OPUS_MODEL` / `ANTHROPIC_DEFAULT_SONNET_MODEL`. Before v2.1.287, Fable and Opus 4.7+ also needed the suffix.
- Troubleshooting: "Failed to get token from azureADTokenProvider: ChainedTokenCredential authentication failed" means configure Entra ID or set `ANTHROPIC_FOUNDRY_API_KEY`; repeated connection errors on the first prompt usually mean `ANTHROPIC_FOUNDRY_RESOURCE` is a placeholder or wrong.
- Calling the Messages API directly against Bedrock / Vertex / Foundry is covered by the anthropic-api-core skill's platforms pages; this page covers routing the Claude Code CLI through these platforms.
- From the changelog only: v2.1.354 makes an older model answer when a model alias and its `--fallback-model` / `fallbackModel` list are all unavailable; v2.1.345 added Microsoft Entra ID sign-in to `/login` for organizations managed in the Enterprise Admin Console.
- Sources: https://code.claude.com/docs/en/microsoft-foundry.md and https://code.claude.com/docs/en/model-config.md, fetched 2026-12-23
- Source: https://code.claude.com/docs/en/changelog.md, fetched 2026-12-23

## Related

- [claude-models-on-google-cloud-anthropic-managed.md](./claude-models-on-google-cloud-anthropic-managed.md)
- [amazon-bedrock.md](./amazon-bedrock.md)
- [google-vertex-ai.md](./google-vertex-ai.md)
- [claude-platform-on-aws.md](./claude-platform-on-aws.md)
