# Nous Tool Gateway

Included with every paid Nous Portal subscription, the Tool Gateway routes Hermes tool calls (web search and extract, image generation, text-to-speech, cloud browser automation) through infrastructure Nous runs, so no separate vendor accounts or keys are needed. Billed pay-as-you-use against the subscription; bring your own keys per tool at any time.

## Signature / Usage

```bash
hermes setup --portal     # fresh install: Nous OAuth + set Nous as provider + enable the gateway
hermes model              # switch provider to Nous Portal; offers to enable the gateway for all tools
hermes tools              # per-tool: pick "Nous Subscription"
hermes portal info        # Portal auth + gateway routing summary
hermes portal tools       # gateway catalog with current routing per tool
hermes status --full
```

```yaml
web:
  backend: nous          # web search/extract via the Tool Gateway
image_gen:
  provider: nous
tts:
  provider: nous
stt:
  provider: nous
browser:
  cloud_provider: nous
```

## Options / Props

| Tool | Selection key | Notes |
|---|---|---|
| Web search & extract | `web.backend` (or `web.search_backend` / `web.extract_backend`) | Search and extract can route independently, e.g. `search_backend: firecrawl`, `extract_backend: nous` |
| Image generation | `image_gen.provider` | One Nous Subscription row spans FAL catalog, native Krea models (Krea 3, Krea 2), Nous Portal image models |
| TTS | `tts.provider` | OpenAI TTS voices |
| STT | `stt.provider` | |
| Cloud browser | `browser.cloud_provider` | Headless cloud Chromium via Browser Use, driven by `browser_exec` over CDP |

| Self-hosted gateway env | Purpose |
|---|---|
| `TOOL_GATEWAY_DOMAIN` / `TOOL_GATEWAY_SCHEME` | Reshape all `{label}-gateway.<domain>` hosts |
| `TOOL_GATEWAY_USER_TOKEN` | Normally auto-populated from Portal login |
| `FIRECRAWL_GATEWAY_URL`, `TOOL_GATEWAY_URL`, `CONNECTOR_GATEWAY_URL` | Pin one host exactly |

## Notes

- The runtime always uses the stored selection; credential presence never reroutes a configured category. `image_gen.provider: fal` without `FAL_KEY` errors rather than falling back. Never-configured categories autodetect from credentials.
- Eligibility: paid subscription; some accounts have a free tool pool, a small allowance for gateway tool calls without a subscription (for image generation it covers the FAL models only).
- `hermes tools` always lists Nous-managed backends (Web, Image, Video, TTS, Browser); selecting one logs you in inline, enabling only that tool without switching the inference provider.
- Enablement checklist after `hermes model`: explicitly configured alternative backends (e.g. `web.backend: searxng`, `browser.cloud_provider: browserbase`) are never offered; env-only configs (e.g. `SEARXNG_URL`, `BROWSER_USE_API_KEY`) are offered unchecked; declined tools are stored in `tool_gateway_declined_tools`.
- Image model is stored as `image_gen.model`; no per-call override. With none set, a paid subscription gets Krea 3 and the free pool gets FLUX 2 Klein 9B. The stored id picks the gateway: native Krea ids (`krea-3`, `krea-2-medium`, `krea-2-large`, `krea-2-medium-turbo`) go to the Krea gateway, FAL catalog ids to FAL, anything else to Nous Portal. Krea 3 generates and edits existing images (up to 4 reference images, `thinking` and `resolution` controls); Krea 2 takes up to 10 style-reference images and optional Enhance upscale. If the Krea gateway refuses a request before starting a job (unreachable, or 429 after its own retries), Hermes reruns it on the FAL default model (`fallback_from` reported); disable with `image_gen.krea.fallback_to_fal: false`; requests with source images never fall back.
- Multiple connector accounts: names are 1-32 characters (lowercase letters, digits, `-`, starting with a letter or digit); no default account; once two or more are active every connector tool takes a `connector_alias` field. Reconnecting replaces an account and keeps the old one as retired; removal is user-only, one account at a time. In the desktop app **Disconnect** signs out every account of the app; with two or more accounts it also offers **Remove one account instead**. Disconnecting or removing deletes nothing in Hermes and does not revoke the grant on the app's side: check that account's own security settings. Manage via the desktop Connectors page, `/connectors` in the TUI, `hermes connectors`, or Nous Portal.
- Every agent (profile) signed in to your Nous account shares its connected apps. Turn an app off for one agent with `hermes -p <agent> connectors disable gmail` (`enable` turns it back on; `hermes connectors list` marks it `off for this agent`), with **Available to this agent** in the agent's **Connections** in Desktop, or with the list `tools.connectors.disabled_connectors` (e.g. `[gmail]`) in that agent's `config.yaml`. The agent then does not find the app's tools in search, and a call to one is refused before it reaches the gateway. This is a setting for your own agents, not a security boundary: an agent can undo it (edit its `config.yaml`, run `hermes connectors enable`, or act through another agent), so do not rely on it to keep data from an agent you do not trust.
- The legacy `use_gateway: true` flag is deprecated and is read as `nous`; it is never written.
- Modal (serverless terminal) is an optional add-on, not part of the default bundle. Direct keys in `.env` are ignored (not deleted) while the selection is Nous Subscription. Expired subscription: gateway tools stop until renewed or switched to direct keys.
- v1.1.1: a failed connector call reports whether the app may already have acted: refused or errored before the app (red), `OUTCOME_UNKNOWN` when no answer showed how a sent call ended (amber; check with a read before resending), or the app ran it but saving output failed (do not repeat). Hermes retries a lost reply only once under the same request key.
- Source: https://hermesagent.com/docs/user-guide/features/tool-gateway (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

### Migration (v0.22 -> v0.23)

- Default image model for paid subscriptions changed from Krea 2 Medium Turbo to Krea 3 (`krea-3`) when `image_gen.model` is unset.
- The cloud-browser row no longer lists `browser_navigate` / `browser_click` / `browser_type` / `browser_vision`; the Nous browser is driven by `browser_exec`. Camofox examples in the enablement checklist were replaced by `browserbase` / `BROWSER_USE_API_KEY` (Camofox is now a plugin, see Browser).

## Related

- [Web Search](./web-search.md)
- [Image Generation](./image-generation.md)
- [TTS](./tts.md)
- [Browser](./browser.md)
- [Tool Search](./tool-search.md)
