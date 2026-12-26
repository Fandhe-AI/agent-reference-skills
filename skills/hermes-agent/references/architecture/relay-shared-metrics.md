# Relay Shared Metrics

NeMo Relay is a normal Hermes runtime dependency where a native wheel is published (elsewhere Hermes runs a no-op host). The built-in shared-metrics integration records allowlisted, pseudonymous counters into SQLite and immutable JSON delta packages; collection and sending are off unless enabled.

## Signature / Usage

```yaml
telemetry:
  shared_metrics:
    enabled: false   # collect locally
    send: false      # transmit to the Nous telemetry service
```

```bash
hermes setup telemetry   # change the answer later (also `hermes tools`)
hermes doctor            # "NeMo Relay Plugins": which plugins.toml files apply
hermes migrate relay     # build plugins.toml from legacy settings
```

## Options / Props

| Item | Behavior |
| --- | --- |
| `send` | Requires `enabled` and never turns it on; `send: true` with `enabled: false` warns and does nothing |
| Plugin files | User `~/.config/nemo-relay/plugins.toml` (or `$XDG_CONFIG_HOME`), then system `/etc/nemo-relay/plugins.toml` |
| `HERMES_NEMO_RELAY_PLUGINS_TOML` | Explicit file replacing the user file; if it fails to load, no Relay plugins run |
| `gateway.telemetry.session_segments` | `on_compaction` (`false`) and `max_turns` (`0`) rotate session spans |

The consent question offers "Share with Nous" or "No thanks" (the terminal default) once per agent; each answer writes both keys. Both keys are read from the agent's own `config.yaml`; a managed overlay cannot set them.

## Notes

- The `observability/nemo_relay` plugin was removed: drop it from `plugins.enabled` and move exporter settings into `plugins.toml`. The legacy `HERMES_NEMO_RELAY_ATOF_*` / `ATIF_*` variables no longer configure exporters.
- Relay also starts OpenTelemetry export on its own when a Relay configuration is active and `OTEL_EXPORTER_OTLP_ENDPOINT` (or a per-signal variant) is set, and those spans carry prompts and responses. Set `[components.config.opentelemetry] enabled = false` or `OTEL_SDK_DISABLED=true` unless wanted. This is separate from shared metrics, which carry no prompts, responses, endpoints, error text or session, task and request IDs.
- Relay plugin configuration is process-wide and applies to every agent in that process; run separate processes for different trust levels, credentials or destinations.
- Sent packages carry a stable random `install_id` per agent. Only packages whose whole period falls inside a recorded consent window are sent.
- Successfully exported local history is kept 30 days; production raw packages are retained without expiry, and there is no self-service remote deletion. `send: false` stops transmission; removing `$HERMES_HOME/telemetry/shared_metrics` resets the local identity but cannot unsend.
- The official page also lists every metric name and its dimensions; they are not reproduced here.
- v1.1.1: the desktop counters now include layout choices. `hermes.desktop.layout` (`sidebar_style` `cards`/`slim`/`rows`, `portal_density` `comfortable`/`compact`, `session_list_density` `compact`/`comfortable`/`detailed`, `shell` `redesign`/`classic`) is one count per Desktop per finished active UTC day, defaults included, only these four fields; split by `shell` first. It ships with the `shared_metrics.desktop_connections` report (same consent, withdrawal and retry rules); absence does not mean defaults.
- v1.1.1: counter `ia.chat_plugin_card.*` (`offered`, `install_clicked`, `declined`) covers the in-chat plugin catalog card, at most once per session, never the plugin name or session ID.
- Source: https://hermesagent.com/docs/developer-guide/relay-shared-metrics (v1.0.8, retrieved 2026-12-24; condensed; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

## Related

- [Relay connector contract](./relay-connector-contract.md)
- [Gateway monitoring](./gateway-monitoring.md)
