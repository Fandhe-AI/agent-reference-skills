---
source: https://docs.grok.com/build/enterprise#configuration
---

# Enterprise: configuration layers

Grok loads configuration from five layers, lowest to highest priority. The highest layer, `/etc/grok/requirements.toml`, is the recommended mechanism for MDM and managed deployments.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/settings

```bash
grok inspect
```

## Options / Props

| Priority | Source | Purpose |
| --- | --- | --- |
| 1 (lowest) | `/etc/grok/managed_config.toml` | System-wide managed config |
| 2 | `~/.grok/managed_config.toml` | Per-user managed config |
| 3 | `~/.grok/config.toml` | User preferences |
| 4 | `~/.grok/requirements.toml` | User-level pinned settings |
| 5 (highest) | `/etc/grok/requirements.toml` | System-level pinned settings |

## Notes

- Settings in `requirements.toml` cannot be overridden by lower layers, remote settings, or user config—use it for compliance-critical policies. All layers support `[[version_overrides]]` for version-conditional patches and `$VAR` expansion.
- System-level policy for MDM and managed deployments: the highest-priority configuration layer is `/etc/grok/requirements.toml`. This is the recommended mechanism for organizations managing Grok at scale via Mobile Device Management (MDM), golden images, configuration management tools, or onboarding scripts.
  - MDM / endpoint management: push the TOML files directly into `/etc/grok/` on managed workstations.
  - Golden images / AMIs: bake the policy files into base images used for developer laptops or CI runners.
- Values pinned in `requirements.toml` use a fail-closed "pin" mechanism: they cannot be overridden by user `config.toml`, environment variables, remote settings, or lower-priority layers. This makes `/etc/grok/requirements.toml` the authoritative source for compliance-critical policies such as disabling telemetry, enforcing sandbox profiles, restricting tools, or pinning specific feature flags.
- Claude Code compatibility (optional): organizations that already use Claude Code and have deployed its `managed-settings.json` file via MDM can continue to rely on that file. Grok reads a subset of policies from it (permission rules, MCP server allowlists, a few telemetry/feedback flags, and marketplace restrictions) for compatibility. Grok's own `/etc/grok/requirements.toml` always takes precedence over the Claude `managed-settings.json` file. The Claude compatibility layer is only relevant for mixed Claude + Grok environments; pure Grok deployments should use `requirements.toml` + `config.toml`.
- Grok Build's managed configuration is separate from Claude Code's managed settings (see anthropic-claude-code-admin) and OpenAI Codex's administration (see openai-codex).
- Source: https://docs.grok.com/build/enterprise (retrieved 2026-12-07)

## Related

- [Settings and config scopes](https://docs.grok.com/build/settings)
- [Enterprise security controls](./enterprise-security-controls.md)
- [Enterprise network](./enterprise-network.md)
