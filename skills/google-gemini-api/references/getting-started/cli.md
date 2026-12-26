---
source: https://aistudio.google.com/docs/cli
---

# Gemini API CLI

The Gemini API CLI (`gemini-api`, open-source beta) is a stateless, zero-dependency command-line client built for AI agents with shell access, scripts, and CI pipelines. Your coding agent can use it to generate text and media, analyze files, and delegate tasks to Gemini managed agents. It works with Antigravity, Claude Code, Cursor, and any standard shell environment. Model and media commands run on the Interactions API; `decide` calls the Decisions API; resource commands (`files`, `models`, `voices`, `environments`, etc.) call their own Gemini API endpoints.

## Signature / Usage

Quick example. Adapted (not in the official docs): the official page pipes the remote installer straight into a shell; here it is downloaded, inspected, then run.

```bash
# 1. Install on macOS or Linux
curl -fsSL -o install.sh https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.sh
less install.sh
bash install.sh

# 2. Set your API key
export GEMINI_API_KEY="YOUR_API_KEY"

# 3. Generate media, analyze a file, or launch a background managed agent
gemini-api image "Minimalist isometric icon of a cloud database" \
  --output-mime-type image/jpeg \
  --out ./assets/db-icon.jpg
gemini-api analyze -i ./docs/quarterly-report.pdf "Summarize the key findings in three bullets."
gemini-api agent run "Compare WebRTC SFU architectures and cite sources" \
  --agent deep-research-preview-04-2026 \
  --background
```

With `-o json`, `image`, `music`, and `video` still write the file to disk and print metadata to `stdout`:

```json
{
  "kind": "image",
  "mime_type": "image/jpeg",
  "path": "/path/to/project/assets/db-icon.jpg",
  "response_id": "v1_...",
  "size_bytes": 2914159,
  "status": "completed"
}
```

When `image` returns multiple files, `path` holds only the first one; read `paths`, `artifacts`, and `count`. `image` also adds `citations` and `text` when the API returns them. `tts -o json` prints `model`, `path`, `mime_type`, `size_bytes`, and optional fields such as `voice_id` and `usage`, without `kind`, `response_id`, or `status`.

### Install the binary

Adapted (not in the official docs): the official page runs the installer by piping `curl` into `bash` (and `iwr ... | iex` on Windows); here the script is downloaded, inspected, then run.

macOS and Linux:

```bash
curl -fsSL -o install.sh https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.sh
less install.sh
bash install.sh
```

To install a specific release, set `GEMINI_VERSION` to a release tag:

```bash
GEMINI_VERSION=<release-tag> bash install.sh
```

Windows (PowerShell). Set `$env:GEMINI_VERSION="<release-tag>"` before running the script to install a specific release:

```powershell
iwr -useb https://raw.githubusercontent.com/google-gemini/gemini-api-cli/main/scripts/install.ps1 -OutFile install.ps1
Get-Content install.ps1
.\install.ps1
```

Go (requires Go 1.26.10 or later). The example installs the latest release; to pin a specific release tag instead of `@latest`, use `@<release-tag>` (for example, `@v0.8.0`):

```bash
go install github.com/google-gemini/gemini-api-cli/cmd/gemini-api@latest
```

Prebuilt binaries: download versioned archives for macOS, Linux, and Windows from GitHub Releases (https://github.com/google-gemini/gemini-api-cli/releases) and place `gemini-api` on your `PATH`; use them to pin exact versions in Docker images and CI. The install scripts support `amd64` and `arm64` and verify SHA-256 checksums. `GEMINI_INSTALL_DIR` overrides the target directory. `install.sh` does not modify `PATH`, while `install.ps1` updates your user `Path`. To upgrade, re-run the installer or `go install`.

### Configure authentication and verify

Create an API key in Google AI Studio and set `GEMINI_API_KEY` in your shell and your agent's subprocess environment:

```bash
export GEMINI_API_KEY="YOUR_API_KEY"
```

`gemini-api` reads `GEMINI_API_KEY` (or `GEMINI_ACCESS_TOKEN` for OAuth 2.0) and does **not** read `GOOGLE_API_KEY`. Priority: CLI flags (`--api-key` / `--access-token`) > environment variables > OS keychain > `~/.config/gemini-api/config.yaml` (`%USERPROFILE%\.config\gemini-api\config.yaml` on Windows; `XDG_CONFIG_HOME` is ignored). If an API key and an access token are set at the same level, the API key wins (pass `--access-token` explicitly on OAuth-only commands such as `files register`).

```bash
# Guided interactive setup (or pass --api-key "$GEMINI_API_KEY" to save directly)
gemini-api auth login

# Check the active credential source
gemini-api whoami

# Preview a request offline (does not touch the network, check the key, or read the keychain)
gemini-api generate "Confirm CLI setup in one sentence." --dry-run

# Verify your active credential against the live API
gemini-api models get gemini-helium
```

Prefer the interactive `auth login` or the environment variable. The `--api-key` form mentioned in the code comment above passes the key as a command-line argument, which can remain visible in shell history and process listings.

`auth login` saves the key to the OS keychain; `--api-key "$GEMINI_API_KEY"` saves it directly without verification. If the keychain is unavailable, fails to write, or times out after 2 seconds, the CLI falls back to plaintext `config.yaml` (mode `0600` on macOS and Linux). Interactive `auth login` also clears a stored OAuth access token. Use `gemini-api configure` for persistent defaults (`--default-output-format`, `--clear`) and interactive OAuth token entry; `--no-keyring` (or `GEMINI_NO_KEYRING=true`, the exact string `"true"`) stores credentials in `config.yaml`. `gemini-api auth logout` clears stored credentials (only `config.yaml` when the keychain is skipped or unavailable, and it still exits `0`).

### Install the agent skill

Install skills or plugins only when the user asks for it. These commands add external content from Google's `google-gemini/gemini-skills` repository (or the copy bundled in the CLI) to the agent; review it before installing.

```bash
# Install the latest skill from GitHub (add --global for all projects)
npx skills add google-gemini/gemini-skills --skill gemini-api-cli

# Or install the copy bundled in the CLI offline, with no Node or npx
# (pass --agent with a name or "all", or --no-interactive, in scripts)
gemini-api install-skill --agent antigravity
```

In Antigravity you can also install the Gemini API plugin (`agy plugin install https://github.com/google-gemini/gemini-skills`), which bundles `gemini-api-cli` with the official Gemini skills and the Docs MCP server. If your environment doesn't support agent skills, add this snippet to `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, or the system prompt:

```markdown
## Gemini API CLI (`gemini-api`)

You have access to `gemini-api` through the shell. Use it to generate text or media (images, speech, music, video), analyze documents and recordings, run structured decisions (`decide`), or run and manage Gemini managed agents.

1. Run `gemini-api --help` or `gemini-api <command> --help` to choose a command and check flags. Avoid printing `--usage` (~59 KB) or `--schema` (~100-110 KB for interaction commands) directly into context; redirect them to a file (`> schema.json`) or filter with `jq` (for example, `gemini-api generate --schema | jq '."$defs".ModelInteraction.properties | keys'`).
2. Preview unfamiliar or complex calls offline with `--dry-run -o json` and confirm every nested `--body` field is preserved in the preview.
3. For a single JSON result or `--jq` filtering on `generate` or `agent run`, pass `--stream=false -o json` (or `--stream=false --jq '<expr>'` so results stay single-object even when `GEMINI_OUTPUT_FORMAT` is set).
4. To chain multi-step workflows, capture the output paths that media and transcription commands print to stdout (if `-o json` or `--agent-mode` is active, use `--jq '(.paths // [.path])[]'` for `image`, `--jq '.path'` for `tts`/`music`/`video`, `--jq '.id'` for `video --async`, `--jq '.results[].path'` for `transcribe`, and `--jq '.name'` for `files upload`), and the `id` values returned by `generate` or `agent run`.
```

### Workflows

Each command defaults to a model suited for its task; pass `--model` (`-m`) to choose another. `gemini-api models` prints the offline catalog and `gemini-api models list` the live models. Four defaults require a paid API key: `gemini-4-neon` (also used for video `transcribe` and `agent run` model runs), `gemini-nano-banana-3`, `lyria-4`, and `gemini-omni-1.2-flash`. The defaults for `tts`, `decide`, and audio `transcribe` are available on the Free tier (voice remixing and replication require Paid Tier 1+). On the Free tier, pass `-m gemini-helium` for text and analysis commands.

Image generation and editing (match `--output-mime-type` to the `--out` extension; opaque prompts default to JPEG, transparent prompts to PNG):

```bash
# Generate a 16:9 JPEG image at 2K resolution (1K, 2K, 4K, or 8K) and capture its path
HERO_PATH=$(gemini-api image "Friendly robot mascot in a sunlit workshop, space on left for headline" \
  --aspect-ratio 16:9 \
  --image-size 2K \
  --output-mime-type image/jpeg \
  --out ./public/images/hero.jpg)

# Edit the generated image
gemini-api image "Add a winter scarf and soft snowfall outside the window" \
  -i "$HERO_PATH" \
  --output-mime-type image/jpeg \
  --out ./public/images/hero-winter.jpg
```

Pass `-i` multiple times to combine reference images. Other image flags: `--background` (`auto`, `transparent`, `opaque`), `--mask` (lossless PNG), `--task` (`upscale` with no prompt, or `svg_layering`), `--input-resolution`, `--thinking-level`, `--search` (`web`, `image`, or `web,image`), `--stdin`, `--raw-response`. `gemini-3.1-flash-image` also supports `--image-size 512`.

Speech synthesis (`gemini-3.8-flash-tts`, default voice `Kore`; `--voice` takes a prebuilt or `voice_<id>` voice, `--voice-prompt` designs one inline, and delivery cues go in `--style` because prompt text is spoken verbatim):

```bash
# Single-speaker speech with delivery style
gemini-api tts "Build succeeded. All integration tests passed." \
  --voice Aoede \
  --style "calm and cheerful" \
  --out ./public/audio/build-ok.wav

# Multi-speaker dialogue with per-turn style cues (exactly two prebuilt voices; synthesize custom voices as separate turns)
gemini-api tts "Alice [excited]: Welcome to the release walkthrough! Bob [calm]: Let's look at what shipped today." \
  --multi-speaker "Alice=Kore,Bob=Puck" \
  --out ./public/audio/release-intro.wav

# Design and store a custom voice on the fly, then speak with it
# (stored voice counts toward project quota and expires after 1 year of inactivity)
gemini-api tts "Welcome to the release briefing." \
  --voice-prompt "Warm, upbeat narrator" \
  --out ./public/audio/welcome.wav
```

```bash
# Design and persist a reusable voice (returns a voice_<id>)
gemini-api voices create \
  --store=true \
  --voice '{"type":"prompted","prompted":{"input":"Warm, calm narrator with a British accent"}}'

# List available voices filtered by language (array filter flags take JSON arrays; --search takes a plain string)
gemini-api voices list --language-code '["en-US"]'
```

Music and video (`lyria-4` makes tracks of roughly 45 seconds to 5 minutes and accepts text plus one instrumental WAV or MP3 reference via `--body`, not images; use `-m lyria-3.5` for image-to-music or `-m lyria-3-clip-preview` for 30-second clips; `video` waits by default, `--async` returns an ID and `gemini-api video --resume <id> --out <path>` resumes):

```bash
gemini-api music "Warm ambient synth and acoustic guitar background track, 95 BPM" \
  --out ./public/audio/bg-track.mp3

gemini-api video "A drone shot of a mountain landscape at sunrise." \
  --aspect-ratio 16:9 \
  --resolution 1080p \
  --out ./public/video/mountain-sunrise.mp4
```

Text generation (`generate` streams to `stdout`):

```bash
gemini-api generate "Write a one-paragraph welcome message for new users of a note-taking app."
```

Add `--stdin` to pipe plain text into the prompt (without it, piped stdin is parsed as a JSON `--body`); `-i` attaches files, `--system` sets a system instruction, `--previous-interaction-id` continues an interaction, and `--store=false` (`generate`, `agent run`) skips storing it. `tts`, `analyze`, and `transcribe` always send `store: false` on interaction requests (`tts --voice-prompt` still creates a stored voice). `requires_continuation` responses continue automatically on `generate`, `agent run`, `image`, and `music` (not for `agent run --background`, `"background": true` in `--body`, or `--agent`); `--auto-continue=false` opts out, `--max-continuations` caps total responses (default `10`), and `--continuation-token` resumes manually.

Document analysis and transcription:

```bash
gemini-api analyze -i ./docs/product-brief.pdf "List the open questions and who owns each one." > open-questions.md

gemini-api transcribe -i ./fixtures/customer-call.mp4 --format srt --out ./fixtures/customer-call.srt
```

`gemini-transcribe-1` (audio) handles up to 8 hours, or 15 minutes with speaker labels (on by default; use `--no-speakers` for longer audio, or `-m gemini-3.5-transcribe` for up to 30 minutes with labels). Video falls back to `gemini-4-neon`. `-i` accepts local paths, `files/<id>` URIs, and public YouTube URLs (`transcribe`: local files and `files/<id>` only). For Office documents, add `--mime-type` if the OS has no matching type (single `-i` only). Local files are sent inline up to about 14 MB cumulative per request; upload larger ones first:

```bash
# In default pretty mode, stdout prints the bare files/<id> URI.
# If GEMINI_OUTPUT_FORMAT or --agent-mode is set, append --jq '.name'.
FILE_URI=$(gemini-api files upload ./recordings/all-hands.mp4 --wait)

gemini-api analyze -i "$FILE_URI" "List action items with owners and timestamps."
gemini-api transcribe -i "$FILE_URI" --format json --out ./recordings/all-hands.json
```

Structured decisions (`decide`, default `gemini-decision-2`; `noul`, `choice`, and `score` questions; `-i` also accepts `https://` links to images, audio, video, and PDFs; pass `-m gemini-decision-1` to keep thresholds calibrated for that model):

```bash
# Single yes/no check over piped text
echo "The blue mug arrived cracked on Wednesday." | \
  gemini-api decide --stdin "Did the item arrive damaged?"

# Route a ticket with a choice question
gemini-api decide -i ./ticket.txt --body '{
  "questions": {
    "queue": {
      "type": "choice",
      "instructions": "Which support queue should handle this message?",
      "criteria": {
        "billing": "Payment, invoice, or refund questions.",
        "replacements": "Damaged, missing, or wrong items.",
        "general": "Product questions and account updates."
      }
    }
  }
}'
```

Run and manage managed agents (`--background` returns an interaction ID immediately):

```bash
# Launch a Deep Research job in the background and capture its interaction ID
RESEARCH_ID=$(gemini-api agent run "Compare open-source vector index benchmarks and cite primary papers." \
  --agent deep-research-preview-04-2026 \
  --background \
  --jq '.id')

# Check status or fetch the finished result while continuing other work
gemini-api agent status "$RESEARCH_ID" -o json
```

`gemini-api agent cancel <id>` stops a job. Run the Antigravity agent in a remote sandbox with `agent run` and `--body '{"environment":"remote"}'`; inspect sandbox files with `environments files` (`list`, `upload`, `download`). For a self-hosted runtime, `environments create --mode self_hosted`, set `GEMINI_ENVIRONMENT_KEY`, and run `environments connect` (preferred over `--environment-key`).

### Custom request bodies

Pass a raw Interactions API JSON payload with `--body` (inline, `@file.json`, or `@-`) on `generate`, `image`, `music`, `video`, and `agent run`; `decide` uses the Decisions API format. Fourteen resource commands also accept `--body` and `--schema`. `tts`, `analyze`, `transcribe`, and the file upload commands accept neither. For slow piped stdin pass `--body @-` (implicit stdin has a 1-second deadline and an idle pipe is skipped silently when other arguments are set).

```bash
# Inspect the JSON Schema for the request body
gemini-api generate --schema > generate-schema.json

# Return schema-constrained JSON and skip storing the interaction
cat logs.txt | gemini-api generate "Extract every error message from these logs." \
  --stdin \
  --body '{
    "response_format": {
      "type": "text",
      "mime_type": "application/json",
      "schema": {
        "type": "object",
        "properties": {"errors": {"type": "array", "items": {"type": "string"}}},
        "required": ["errors"]
      }
    },
    "store": false
  }'
```

`--body` merges with flags. On `generate`, `image`, `music`, `video`, `agent run`, and `decide`, conflicting keys exit `2` (`-i`, `--stdin`, `image --mask`, and `music -f` merge into `input`; `image --search` appends to `tools` unless `google_search` is present). On resource commands flags override `--body` (`credentials` `--body-param` exits `2`). Unknown top-level keys exit `2` on those intent commands, `decide`, and `credentials`; other resource commands warn and drop them (exit `2` with `--agent-mode`). Unknown nested keys exit `2` on `decide`, can be dropped silently in typed objects such as `generation_config`, and usually pass through in `response_format`; verify with `--dry-run -o json`.

## Options / Props

Commands (`gemini-api --help` lists all, `gemini-api explore` browses them, `gemini-api version` / `-v` shows the version, `gemini-api completion` generates `bash`, `fish`, `powershell`, `zsh` completions):

| Group | Command | Default model | What it does |
| :--- | :--- | :--- | :--- |
| Create | `generate` | `gemini-4-neon` | Generates text and streams it to `stdout` (`--stream=false` returns one complete result). |
| Create | `image` | `gemini-nano-banana-3` | Generates or edits images (`-i`), writes one or more image files (default format depends on model; pass `--output-mime-type image/png` or `image/jpeg` to match `--out`), and prints each path (one per line). |
| Create | `tts` | `gemini-3.8-flash-tts` | Synthesizes 24 kHz mono WAV speech (one or two speakers) with optional `--style` and `--voice-prompt`, and prints the output path. |
| Create | `music` | `lyria-4` | Generates music tracks, writes the audio file (48 kHz stereo MP3 by default, or WAV with `--body`), and prints its path. |
| Create | `video` | `gemini-omni-1.2-flash` | Generates or edits MP4 clips and waits until done (`--async` returns an ID immediately). |
| Understand | `analyze` | `gemini-4-neon` | Answers questions about PDFs, images, audio, video, CSV and text files, Office documents, or public YouTube URLs. |
| Understand | `decide` | `gemini-decision-2` | Evaluates yes/no, pick-one, and rating questions about text or media and returns calibrated probabilities. |
| Understand | `transcribe` | `gemini-transcribe-1` *(audio)* / `gemini-4-neon` *(video)* | Writes speaker-labeled, timestamped transcripts (`md`, `text`, `json`, or `srt`) and prints the output paths. |
| Manage | `agent` | `gemini-4-neon` *(model runs)* | Runs models or managed agents (`run`, `status`, `cancel`, `delete-interaction`), manages custom agent definitions (`[Experimental]` `create`, `list`, `get`, `update`, `delete`), and manages reusable agent templates (`templates` `create`, `list`, `get`, `update`, `delete`). |
| Manage | `voices` | — | Designs, remixes, replicates, lists, inspects, and deletes custom voices (`create`, `list`, `get`, `delete`). The `list` subcommand returns both prebuilt and custom voices. |
| Manage | `files` | — | Manages files in the Files API (`upload`, `list`, `get`, `delete`, `generated-files-list`, and `register` for Cloud Storage files using OAuth 2.0 `--access-token`). |
| Manage | `models` | — | Bare `models` prints the offline curated model catalog; `models list` (with optional `--all`) and `models get <id>` query the live API. |
| Manage | `configure`, `auth`, `whoami` | — | Configures credentials and defaults (`configure`), manages stored credentials (`auth login`, `auth whoami`, `auth logout`), and shows active auth state (`whoami`). |
| Manage | `install-skill` | — | Installs the bundled `gemini-api-cli` agent skill offline for supported coding agents (`--agent`, `--global`, `--dry-run`). |
| Advanced | `environments` | — | Manages hosted and self-hosted sandbox environments (`[Experimental]` `create`, `list`, `get`, `delete`), workspace files (`[Experimental]` `files list`; `files upload`, `files download`), and self-hosted runtimes (`connect`, `poll`, `serve`). |
| Advanced | `credentials` | — | `[Experimental]` Manages stored server-side credentials (`create`, `list`, `get`, `update`, `delete`) for managed agents. |
| Advanced | `webhooks` | — | Manages webhook endpoints and signing secrets (`create`, `list`, `get`, `update`, `ping`, `rotate-signing-secret`, `delete`). |
| Advanced | `triggers` | — | `[Experimental]` Inspects, runs, updates, and deletes existing cron triggers (`list`, `get`, `update`, `run`, `list-executions`, `delete`). Creating new triggers via the CLI is not yet supported. |

Design choices that keep the CLI reliable for agents:

- Offline schema lookup: `--usage` emits the command tree in KDL (about 59 KB); `--schema` emits the JSON Schema for `--body` (about 100-110 KB for interactions, about 24 KB for `decide`). Redirect or filter with `jq` instead of dumping into agent context.
- Files on disk, paths on `stdout`: media and transcription commands print only output paths, one per line.
- Dry runs and structured output: `--dry-run` validates, redacts credentials, and previews the request offline without reading the keychain. `-o json`, `-o toon`, or `--jq` give machine-readable output; `--agent-mode` defaults non-streaming output to compact TOON with structured JSON errors on `stderr`. API request commands never prompt unless you pass `--interactive`; setup commands (`configure`, `auth login`, `install-skill`) open a form on a TTY without flags (`--no-interactive` or `--agent-mode` prevents it), and `explore` requires a TTY.
- Stateless by default: chain steps with `--previous-interaction-id`, a `files/<id>` URI, or a background interaction ID.

Exit codes:

| Code | Meaning |
| :--- | :--- |
| `0` | The command succeeded (bare `auth login --agent-mode` also exits `0` with status `action_required`). |
| `1` | Runtime or API error (network, `402`, `429`, `404`, `5xx`, disabled service or billing, `--max-continuations` reached, `decide` safety block); also interactions ending `failed` or `cancelled`, or `incomplete` / `budget_exceeded` on `video`, `tts`, `analyze`, `transcribe`, and `image` / `music` with no media. |
| `2` | Usage or validation error: unknown flag, missing input, conflicting flag and `--body` key, or request validation failure (typically HTTP `400` or `422`). |
| `3` | Authentication or authorization failure (typically HTTP `401` or `403`, or `400` on a rejected API key). |

`gemini-api --help-global` lists global flags (authentication, output, network, diagnostics).

Choosing a Gemini tool:

| Tool | What it does | When to use it |
| :--- | :--- | :--- |
| Gemini API CLI (`gemini-api`) | Calls Gemini models and managed agents from any shell. | Your coding agent, shell script, or CI job needs to generate media, analyze files, or run a background research agent with zero project dependencies. |
| Google GenAI SDKs | Imports Gemini client libraries into Python, TypeScript, JavaScript, Go, Java, or C# code. | You are building Gemini features into your application, backend service, or real-time Live API session. |
| Gemini Docs MCP and skills | Gives coding agents live documentation search and current SDK rules. | Your coding agent is writing application code that imports a Google GenAI SDK. |

## Notes

- `gemini-api` is an open-source beta release that evolves alongside the Interactions API. Breaking changes can occur between minor versions. Pin a specific release version (https://github.com/google-gemini/gemini-api-cli/releases) in automated agent environments and CI pipelines.
- `gemini-api` is a stateless API client, not an interactive coding agent. The official page states it is separate from `@google/gemini-cli`, which it calls deprecated (Gemini CLI itself is covered by the `google-gemini-cli` skill). It is also distinct from Claude Code, the Claude API CLI `ant`, and OpenAI Codex CLI (see anthropic-claude-code, anthropic-models-sdks, openai-codex).
- Treat `GEMINI_API_KEY` as a secret. In CI, inject the key from your secret store instead of committing it to a repository or build file.
- The official install one-liners pipe a script from the `main` branch of `google-gemini/gemini-api-cli` into a shell (`| bash`, `| iex`). Prefer the download, inspect, then run forms above, and pin a release with `GEMINI_VERSION` or prebuilt archives.
- API version: unlike the latest Google GenAI SDKs (default `v1`), `gemini-api` defaults to `v1beta` so that `v1beta` endpoints and models work; override with `--api-version` or `GEMINI_API_VERSION`.
- Streaming and `--jq`: pass `--stream=false` with `-o json` on `generate` and `agent run` to get one JSON object instead of NDJSON SSE events; also add it when combining `--jq` with `-o` or `GEMINI_OUTPUT_FORMAT`.
- Limits: inline `-i` inputs share a cumulative cap of about 14 MB raw data (20 MB with base64); Files API uploads are up to 2 GB per file (50 MB for PDFs and Office/OpenDocument files) and are deleted after 48 hours.
- Flag syntax: `-o` is always `--output-format` (`--out` has no short flag). API array flags (`files register --uris`, `webhooks create --subscribed-events`, `voices list` filters other than `--search`) take one JSON array string; `-i` and `-H` are repeatable only; `image --search` is comma-separated only; `install-skill --agent` and `configure --clear` accept both.
- No bidirectional streaming: model and media calls use HTTP, SSE, and async polling (only self-hosted `environments connect` / `serve` open `wss://` connections). For real-time voice, video, or interactive worlds use the Live API or Genie 4 with the Google GenAI SDKs.
- Released October 27, 2026 as "Gemini API CLI (`gemini-api`) beta" (release notes, https://aistudio.google.com/docs/changelog, fetched 2026-11-14).
- Source: https://aistudio.google.com/docs/cli (`.md` twin fetched 2026-12-26)

## Related

- [coding-agents.md](./coding-agents.md)
- [interactions-overview.md](./interactions-overview.md)
- [libraries.md](./libraries.md)
