# Hermes Agent with Gemini

Run Gemini models from Google in Hermes Agent using a Google AI Ultra plan (system-browser sign-in) or a Gemini API key (native AI Studio / Gemini API, not the OpenAI-compatible endpoint).

## Signature / Usage

```bash
# Option 1: Google AI Ultra plan
hermes model
# 1. Choose "Google (Google AI Ultra plan or Gemini API key)"
# 2. Select "Sign in with Google (AI Ultra)"
# 3. Complete sign-in in your system browser and approve consent
# 4. Hermes connects your Google AI Ultra plan and preselects Gemini 4 Hydrogen
hermes chat
```

```bash
# Option 2: Gemini API key
echo "GOOGLE_API_KEY=..." >> ~/.hermes/.env
hermes model
# → Choose "Google (Google AI Ultra plan or Gemini API key)" → "Gemini API key"
hermes chat
```

```yaml
model:
  default: gemini-3.8-flash
  provider: gemini
  base_url: https://generativelanguage.googleapis.com/v1beta
```

Remote host sign-in (Method A, SSH port forwarding): start sign-in on the remote host, then on the laptop:

```bash
ssh -N -L <port>:127.0.0.1:<port> user@remote-vm
```

Switch mid-session: `/model gemini-4-hydrogen`, `/model gemini-3.8-flash`, `/model gemini-flash-lite-latest`. Diagnostics: `hermes doctor`. Gateway: `hermes gateway setup`, `hermes gateway start`.

## Options / Props

| Feature | Google AI Ultra plan | Gemini API key |
|---------|----------------------|----------------|
| Credential | `Sign in with Google (AI Ultra)` in the system browser | `GOOGLE_API_KEY` or `GEMINI_API_KEY` from Google AI Studio |
| Billing | Eligible Google AI Ultra subscription, no Google Cloud project | Pay-as-you-go via a billing-enabled Google Cloud project |
| Data governance | Gemini API Unpaid Services Terms (logged for model improvement and human review; not Zero Data Retention) | Paid Services Terms on a billing-enabled project |
| Models | `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-4-carbon`, `gemini-3.5-flash-lite`, `gemini-flash-lite-latest` | Full Gemini and Gemma catalog, including long decode |
| Allowance | Shared monthly allowance pooled across supported Gemini models in third-party apps (separate from AI Studio and Antigravity) | Project-level API rate limits |
| Session lifetime | Re-sign in every 7 days | Until rotated or revoked |

| Name | Type | Description |
|------|------|-------------|
| `GOOGLE_API_KEY` / `GEMINI_API_KEY` | env | API key; both names checked for the `gemini` provider |
| `GEMINI_BASE_URL` | env | Endpoint override; host-root URLs get `/v1beta` appended |
| `tts.gemini.base_url` | config | Gemini TTS base URL (same normalization) |
| `providers.gemini.gemini_api` | config | `interactions`, `generate_content` or `auto` (default); per-model `providers.gemini.models.<id>.gemini_api` wins |

Google AI Ultra plan models:

| Model | Model ID | `thinking_level` values | Default |
|-------|----------|-------------------------|---------|
| Gemini 4 Hydrogen (default) | `gemini-4-hydrogen` | `low`, `medium`, `high`, `xhigh` | `high` |
| Gemini 4 Neon | `gemini-4-neon` | `low`, `medium`, `high`, `xhigh` | `high` |
| Gemini 4 Carbon | `gemini-4-carbon` | `low`, `medium`, `high` | `medium` |
| Gemini 3.5 Flash-Lite | `gemini-3.5-flash-lite` | `minimal`, `low`, `medium`, `high` | `low` |
| Gemini Flash-Lite (Latest) | `gemini-flash-lite-latest` | `minimal`, `low`, `medium`, `high` | `low` |

Gemini 4 models: 1,048,576 total context (65,536 max out); Flash-Lite models: 1,048,576 in / 65,536 out.

Gemini API key models:

| Model | ID |
|-------|----|
| Gemini 4 Neon (paid tier only) | `gemini-4-neon` |
| Gemini Helium (1M context window; temporary alias `gemini-4-helium`) | `gemini-helium` |
| Gemini 4 Hydrogen (free and paid tiers) | `gemini-4-hydrogen` |
| Gemini 4 Carbon (paid tier only) | `gemini-4-carbon` |
| Gemini 4 Argon (flagship reasoning) | `gemini-4-argon` |
| Gemini 3.8 Flash (recommended default Flash) | `gemini-3.8-flash` |
| Gemini 3.7 Flash | `gemini-3.7-flash` |
| Gemini 3.1 Pro Preview | `gemini-3.1-pro-preview` |
| Gemini 3.5 Flash-Lite | `gemini-3.5-flash-lite` |
| Aliases | `gemini-pro-latest`, `gemini-flash-latest`, `gemini-flash-lite-latest` |
| Gemma 4 31B IT / 26B A4B IT (evaluation tier, API key only) | `gemma-4-31b-it` / `gemma-4-26b-a4b-it` |

Gemini 4 Argon and Carbon reasoning effort mapping (API key):

| Hermes effort | `thinkingLevel` | Total output budget |
|---------------|-----------------|---------------------|
| `none`, `minimal`, `low` | `low` (thoughts hidden for `none`) | Per-request cap |
| `medium` (Google's default) | `medium` | Per-request cap |
| `high` | `high` | Per-request cap |
| `xhigh` | `high` | 262,144 tokens (long decode) |
| `max`, `ultra` | `high` | 1,048,576 tokens minus the input (long decode) |

Gemini 4 Hydrogen and Neon have a fourth level: Hermes sends `xhigh` for the `xhigh`, `max` and `ultra` efforts, with the same output budgets; Google's default level for them is `high`.

Gemini Helium supports five levels: `minimal`, `low`, `medium`, `high` (Google's default) and `xhigh`. Unlike Argon, Carbon, Hydrogen and Neon (which reject `minimal` and stay at `low`), Hermes maps `none` and `minimal` to `minimal` (thoughts hidden for `none`) and sends `xhigh` for `xhigh`, `max` and `ultra`.

Sign out vs. disconnect:

| Action | CLI command | Effect |
|--------|-------------|--------|
| Sign out on this device | `hermes auth logout google-ai-ultra` | Deletes local tokens and the device-bound signing key on this machine only |
| Disconnect Google Account | `hermes auth disconnect google-ai-ultra` | Revokes the grant with Google and deletes local credentials on this machine |

## Notes

### Google AI Ultra plan

- Requires an active Google AI Ultra subscription on a personal Google Account (Google AI Pro is not eligible). Plan sign-in does not provide Zero Data Retention or Enterprise Private guarantees; use a Gemini API key on a billing-enabled project (or the Vertex AI guide) for confidential codebases.
- Desktop: Settings → Providers → Accounts (or Other providers during onboarding) → Sign in with Google (AI Ultra).
- Credentials are kept in the OS credential vault when available (macOS Keychain, Windows Credential Manager, Linux Secret Service); otherwise a `0600` file outside project workspaces. They are stripped from agent shell subprocesses and scrubbed from logs. Grants expire 7 days after sign-in with no silent renewal.
- Remote VMs, containers and SSH hosts: always start sign-in from the remote machine. Credentials are bound to the device where you enroll; copying credential files from a laptop is rejected by Google. Method B (manual callback paste): open the printed URL locally, approve, copy the full `http://127.0.0.1:<port>/...?code=...&state=...` URL from the (connection-refused) address bar, paste it into the remote prompt.
- Thinking-level scales: Hydrogen / Neon four-level (`minimal` unsupported); Carbon three-level; Flash-Lite models support `minimal` (thinking off), not `xhigh`. Background tasks (titles, summaries) route to Flash-Lite.
- Supported: stateless streaming tool loops, signed reasoning step replay, inline multimodal inputs, server-side `code_execution` and `url_context`, implicit prefix caching from 4,096 tokens. Google Search grounding, Deep Research, File Search, image generation and TTS need a Gemini API key.
- Allowance: one pooled monthly allowance (input, cached input at a discount, output and thought tokens count); no gauge, limits surface as HTTP `429` on a rolling monthly window. On `429` Hermes pauses all supported Gemini models (no auto-retry, no silent provider switch) and shows a reset countdown when available and offers a Gemini API key (Ultra subscribers can also claim monthly Gemini API credits in Google AI Studio) to continue without interruption. Per-minute burst limits are retried with backoff. `403` / `402` means the subscription is missing, lapsed or downgraded (upgrade at https://ai.dev/ultra or use a Gemini API key).
- Sign-out and disconnect remove only authentication credentials, not sessions, memory, skills or config. Connected apps can also be revoked in Google Account Connections. Forks and redistributions need their own Google Cloud client registration and do not get plan access unless Google approves it.

### Gemini API key

- A billing-enabled Google Cloud project is strongly recommended; free-tier quotas are too small for agent sessions. No extra Python package is needed.
- Hermes keeps an OpenAI-shaped loop and translates: `messages[]` to `contents[]`, system prompts to `systemInstruction`, tool schemas to `functionDeclarations`, tool results to `functionResponse` parts. Type arrays like `["number","null"]` become scalar type plus `nullable`; multi-type unions use `anyOf`. Thought signatures on Gemini 3 / 4 reasoning and function-call steps are preserved and replayed.
- Prefer the native endpoint over `https://generativelanguage.googleapis.com/v1beta/openai/`. The native path applies only on `generativelanguage.googleapis.com` or the Vertex AI express host; a proxy on another host is treated as OpenAI-compatible. If `GEMINI_BASE_URL` was set to the `/openai` URL, change it to `https://generativelanguage.googleapis.com/v1beta` or remove it.
- Interactions API: Gemini 3 and later models (and the `gemini-*-latest` aliases) go through Google's Interactions API on the AI Studio host; older Gemini and Gemma models use `generateContent`. Calls are stateless (`store: false`) except long decode (Gemini 4 at `xhigh` and above), which sets `store: true` (retained 55 days on the paid tier, 1 day on the free tier). A Vertex AI express or proxy base URL always uses `generateContent`. A changed `gemini_api` setting applies to the next request.
- Express-mode keys (`AQ.` prefix) are issued for both AI Studio and Vertex express; the base URL decides the surface. For a Vertex express key set `GEMINI_BASE_URL=https://aiplatform.googleapis.com` (with or without `/v1beta1`). The earlier automatic `AQ.` reroute is gone: with the URL unset, requests go to AI Studio and a Vertex express key gets `403 PERMISSION_DENIED`. For `global`-only models (Gemini 4 Argon) use `https://aiplatform.googleapis.com/v1beta1/projects/<project>/locations/global`. Express keys are separate from the service-account / ADC-based Vertex AI provider.
- Long decode (`xhigh` / `max`) uses `continuationToken` resends on `finishReason: CONTINUATION`; only on native API-key endpoints (AI Studio and Vertex express), not the `/openai` endpoint, OpenRouter or the Vertex AI provider. Without it one request stops at 65,536 output tokens streaming (32,768 non-streaming). Summed hop usage is priced as billed; compaction and the context meter use the first hop's prompt size.
- Google is deprecating the Gemini 2.5 chat models on December 1: migrate `gemini-2.5-pro` to `gemini-3.8-flash` (or `gemini-4-hydrogen` / `gemini-4-carbon`) and `gemini-2.5-flash` to `gemini-3.5-flash-lite` (or `gemini-3.8-flash`), including auxiliary task overrides.
- Use native IDs (`gemini-3.8-flash`), not OpenRouter-style `google/gemini-3.8-flash`. The `*-latest` aliases advance automatically and may change API-key charges; use explicit IDs for reproducibility. Gemma is free-tier-only with low caps and hidden from the default picker; set it directly in config. Model availability changes; rerun `hermes model`.
- `/model` switches among configured models only; it does not start sign-in or collect keys. `hermes doctor` checks Google sign-in credentials or `GOOGLE_API_KEY` / `GEMINI_API_KEY`. Works with all gateway platforms.
- Troubleshooting: "Gemini native client requires an API key" (set a key, rerun `hermes model`); "This Google API key is on the free tier" (enable billing or use plan sign-in); "404 model not found" (pick another model); `400` region not supported (check Google's available regions); "429 quota exceeded" on Gemma (move to a paid model); copied credentials rejected (remove them and sign in on the remote host); schema errors (upgrade Hermes).
- Source: https://hermesagent.com/docs/guides/google-gemini (v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)

### v1.0.8 additions

- The `gemini` and `google-ai-ultra` providers (including the aliases `google`, `google-gemini` and `google-ai-studio`) ship as the official `google` plugin and are updated with plugin releases. New installs get it by default and existing Gemini users are migrated automatically; if `hermes model` does not offer Google, run `hermes plugins install google`. The native provider needs no extra Python package.

## Related

- [google-vertex](./google-vertex.md)
- [aws-bedrock](./aws-bedrock.md)
