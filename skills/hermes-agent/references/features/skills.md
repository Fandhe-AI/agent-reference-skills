# Skills

Skills are on-demand knowledge documents following the agentskills.io open standard. They live in `~/.hermes/skills/` and are loaded progressively to minimise token usage.

## Desktop install links

Skill cards on the Hermes Marketplace (https://hermesagent.com/marketplace) have an **Install in Hermes** button that opens Hermes Desktop with a source-qualified target (`official/...` for optional skills, an explicit repository path for bundled skills). The card's CLI command uses the same target:

```text
hermes://skill/install?identifier=official%2Fsecurity%2F1password
```

Desktop shows **Install "skill-name"?** with **Source** and **Install to** rows; installation goes through the normal Skills Hub pipeline (security scan, action log), and a link cannot bypass scanning or pick a different profile. The `skill/install` route needs an updated Desktop build; otherwise copy the card's CLI command.

## Starting with a blank slate

By default every profile is seeded with the bundled catalog and each `hermes update` adds newly bundled skills. For no bundled skills: the installer has no `--no-skills` flag (its Blank Slate setup stage asks; non-interactive installs seed the catalog, so run `hermes skills opt-out` afterwards), named profiles use `hermes profile create research --no-skills`, and existing profiles use:

```bash
hermes skills opt-out            # stop future seeding; nothing on disk is touched
hermes skills opt-out --remove   # also delete UNMODIFIED bundled skills (confirms first)
hermes skills opt-in --sync      # undo: remove the marker and re-seed now
```

All paths write a `.no-bundled-skills` marker into the profile directory. `--remove` only deletes bundled skills byte-identical to the installed version; edited, hub-installed, and hand-written skills are kept.

## Using Skills

Every installed skill is a slash command (`/architecture-diagram sketch the request flow for our API`; bare `/architecture-diagram` loads it and lets the agent ask). Up to 5 leading `/skill` tokens are loaded in one message (`/github /test-driven-development fix issue #123`); parsing stops at the first token that is not an installed skill. `/plan [request]` is a built-in command that writes a markdown plan under `.hermes/plans/`.

## Learning a skill from sources (`/learn`)

`/learn` turns anything you can describe into a reusable skill: a local SDK or doc directory, a URL, the workflow just performed, pasted notes, or a book / paper stack (which becomes a knowledge-base skill: lean `SKILL.md` plus one distilled file per chapter or topic under `references/`). The live agent gathers the material with its normal tools and saves via `skill_manage`, so the write-approval gate applies. Works in the CLI, gateway, TUI, and dashboard (Skills page has a **Learn a skill** button).

```bash
/learn the REST client in ~/projects/acme-sdk, focus on auth + pagination
/learn https://docs.example.com/api/quickstart
```

## Skill output and media delivery

A bare absolute media path in a response is auto-detected, stripped from the text, and delivered natively (Telegram photo, Discord attachment). `[[audio_as_voice]]` promotes audio to native voice bubbles (Telegram, WhatsApp). `[[as_document]]` (once per response, stripped before delivery) delivers every media path as a document attachment instead of a re-compressed image.

## Secure Setup on Load

Skills can declare `required_environment_variables` (see below); a missing value is requested securely only when the skill is loaded in the local CLI (skippable). Messaging surfaces never ask for secrets in chat. Declared variables are passed through to `execute_code` and `terminal` sandboxes; for other variables use `terminal.env_passthrough`. Non-secret settings are declared under `metadata.hermes.config` (key, description, default, prompt) and stored under `skills.config`.

## Redirecting Skill Creation (`skills.create_dir`)

```yaml
skills:
  create_dir: /opt/brain/skills
```

`skill_manage` create writes there (and the agent's instructions render that path); skills under it appear in the index, `skills_list`, `skill_view`, and slash commands. Existing skills are modified in place; bundled sync, the hub, and the curator keep operating on the local dir. `~` and `${VAR}` are expanded; relative paths resolve against the Hermes home.

## Project-Local Skills

Repos can carry skills in `<project-root>/.hermes/skills/` or `<project-root>/.agents/skills/` (root = nearest ancestor with `.git`). They are not auto-loaded from arbitrary repos: the banner shows a notice and you run:

```bash
hermes skills trust             # trust the current repo (or: hermes skills trust ~/myproject)
hermes skills untrust           # revoke
```

Trusted roots are stored in `skills.trusted_project_dirs`; `skills.project_discovery: false` disables the feature. Precedence: `project → local (~/.hermes/skills/) → skills.create_dir → external_dirs`. Project skills are tagged `[project]`, never modified by the curator, and every one is scanned like hub installs; a `dangerous` verdict quarantines it. Cron and other non-interactive surfaces inherit the interactive trust decision. Duplicate names across directories resolve by precedence; two different skills with one name in one directory are listed by relative path and loading the bare name fails with an "Ambiguous skill name" error.

## Bundled skill updates (`hermes skills reset`)

On install and every `hermes update`, bundled skills sync into `~/.hermes/skills/` with a manifest `~/.hermes/skills/.bundled_manifest` of origin hashes. Unchanged skills update; changed ones are treated as user-modified and skipped. `hermes skills diff <name>` prints a unified diff between your copy and the current bundled version, so you can see what a reset would lose. To abandon edits:

```bash
# Safe: clears the manifest entry for this skill. Your current copy is preserved,
# but the next sync re-baselines against it so future updates work normally.
hermes skills reset himalaya

# Full restore: also deletes your local copy and re-copies the current bundled
# version. Use this when you want the pristine upstream skill back.
hermes skills reset himalaya --restore

# Non-interactive (e.g. in scripts or TUI mode) — skip the --restore confirmation.
hermes skills reset himalaya --restore --yes
```

Also available in chat as `/skills reset <name> [--restore]`. Each profile has its own manifest.

## Progressive Disclosure Architecture

| Level | Call | Returns | ~Tokens |
|-------|------|---------|---------|
| 0 | `skills_list()` | Names + metadata for all skills | ~3k |
| 1 | `skill_view(name)` | Full SKILL.md content | varies |
| 2 | `skill_view(name, path)` | Single reference file | varies |

The agent only loads deeper levels when the skill is genuinely needed.

## SKILL.md Format

Skills use YAML frontmatter followed by structured markdown sections.

**Frontmatter fields:**

| Field | Description |
|-------|-------------|
| `name` | Unique skill identifier |
| `description` | One-line summary |
| `version` | Semantic version |
| `platforms` | `macos` / `linux` / `windows` (omit for all) |
| `tags` | Discovery tags |
| `category` | Grouping category |
| `fallback_for_toolsets` / `fallback_for_tools` | Show only when listed tools are absent |
| `requires_toolsets` / `requires_tools` | Show only when listed tools are present |
| `required_environment_variables` | Credentials the skill needs |

**Content sections:** When to Use, Procedure, Pitfalls, Verification.

## Conditional Activation

```yaml
metadata:
  hermes:
    fallback_for_toolsets: [web]      # Show ONLY when these toolsets are unavailable
    requires_toolsets: [terminal]     # Show ONLY when these toolsets are available
    fallback_for_tools: [web_search]  # Show ONLY when these specific tools are unavailable
    requires_tools: [terminal]        # Show ONLY when these specific tools are available
```

In the v0.22.2 docs these fields are nested under `metadata.hermes`. Skills without conditional fields are always shown.

## External Skill Directories

```yaml
# ~/.hermes/config.yaml
skills:
  external_dirs:
    - ~/.agents/skills
    - /home/shared/team-skills
    - ${SKILLS_REPO}/skills
```

External directories are not write-protected: `skill_manage` creates new skills locally but changes existing ones where they are found, including under `external_dirs` (`patch`, `write_file`, `remove_file`, `delete`). Use filesystem permissions if shared skills must stay read-only. Local skills take precedence over external versions. Non-existent paths are silently ignored.

## Agent-Managed Skills

Agents autonomously create and update skills via the `skill_manage` tool when:
- Working out a multi-step workflow worth repeating
- Discovering non-trivial solutions after encountering errors
- Receiving corrections from the user

Available actions: `create`, `patch` (preferred; with `content` it rewrites the whole `SKILL.md`, and `edit` is the legacy alias for that), `delete`, `write_file`, `remove_file`.

The write-approval gate does not cover direct edits of skill files by the generic file tools or the terminal.

## Skill Bundles

Group multiple skills under a single slash command for recurring task combinations.

```bash
# Create a bundle for backend feature work
hermes bundles create backend-dev \
  --skill github \
  --skill test-driven-development \
  --skill requesting-code-review \
  -d "Backend feature work — review, test, PR workflow"
```

Bundles are stored in `~/.hermes/skill-bundles/<slug>.yaml`. The filename stem becomes the slash command (`/backend-dev`).

## Bundled Skills (Opt-In/Out)

Hermes ships with bundled skills seeded on install and every `hermes update`.

```bash
hermes skills opt-out            # Stop future seeding
hermes skills opt-out --remove   # Delete unmodified bundled skills
hermes skills reset skill-name --restore   # Restore a bundled skill to baseline
```

## Skills Hub

| Source | Description | Trust |
|--------|-------------|-------|
| `official` | Built-in optional skills | Automatic |
| `skills-sh` | Vercel's public directory | Excluded since v1.1.1 (refused) |
| `well-known` | URL discovery via `/.well-known/skills/index.json` | Community |
| `github` | Direct repo installs | Trusted for the listed trusted repos (such as `openai/skills`), otherwise Community |
| `lobehub`, `browse-sh` | Community marketplaces | Community |
| `clawhub` | ClawHub marketplace | Excluded since v1.1.1 (refused) |
| Direct HTTPS URL (`url`) | `SKILL.md` plus explicitly referenced support files; name resolved from frontmatter, URL slug, prompt, or `--name` | Community |

Identifiers are source-qualified (e.g. `official/security/1password`). Unfiltered searches use a cached centralized index and fall back to a live query of LobeHub and well-known endpoints (max 8 seconds) when it has no match.

```bash
hermes skills browse              # Browse all hub skills (official first)
hermes skills browse --source official
hermes skills search kubernetes
hermes skills install openai/skills/k8s
hermes skills check    # detect upstream updates
hermes skills update   # reinstall changed skills
hermes skills reset skill-name --restore   # restore bundled version
```

Official optional skills (`hermes skills install official/...`) can lose their hub metadata, for example after a manual copy or an install from an older release. Repair it:

```bash
# Metadata only: record hub provenance for active copies that exactly match
# the official source. No skill files change.
hermes skills repair-official 1password
hermes skills repair-official all

# Replace missing or changed copies with the official source. Existing copies
# are moved to ~/.hermes/skills/.restore-backups/ first. Asks for confirmation
# unless you pass --yes.
hermes skills repair-official 1password --restore
```

## Security & Trust Levels

All hub skills are scanned for exfiltration, injection, destructive commands, and supply-chain threats.

| Level | Applies To |
|-------|-----------|
| `builtin` | Ships with Hermes |
| `official` | Optional bundled skills |
| `trusted` | Known repos (e.g. `openai/skills`, `anthropics/skills`, `huggingface/skills`, `NVIDIA/skills`, `wandb/skills`, `qdrant/skills`, `pinecone-io/skills`, `makenotion/skills`, `Airtable/skills`, `Shopify/Shopify-AI-Toolkit`) |
| `community` | Everything else |

The `--force` flag overrides non-dangerous policy blocks but cannot bypass `dangerous` verdicts. If the destination contains a skill the Hub does not manage, installation fails even with `--yes`: move the directory first, or use `--force` to replace it and all its files.

## Environment Variable Declaration

```yaml
required_environment_variables:
  - name: TENOR_API_KEY
    prompt: Tenor API key
    help: https://developers.google.com/tenor
    required_for: full functionality
```

Declared variables are automatically passed to `execute_code` and `terminal` sandboxes.

## Directory Layout

```
~/.hermes/skills/
├── category/skill-name/
│   ├── SKILL.md          (required)
│   ├── references/
│   ├── templates/
│   ├── scripts/
│   └── assets/
├── .hub/                 (registry state, audit logs)
└── .bundled_manifest
```

Skills surface as slash commands (`/skill-name`) and respond to natural language queries.

## Notes

- `hermes sync` (Skill Sync) was removed in v0.22.0.
- Bundled-skill opt-out: `hermes skills opt-out --remove` deletes only unmodified bundled skills; `opt-in --sync` re-seeds immediately.
- Skill Bundles are managed with `hermes bundles` (`list`, `show`, `create`, `delete`, `reload`).
- Locking one skill: `hermes curator lock <skill>` (or the lock switch in Desktop) keeps it readable and auto-loadable, but `skill_manage`, `write_file`, `patch` and `terminal` all refuse to change it in every kind of session; your own edits still work. See the curator page, "Locking a skill". `skills.guard_agent_created` is a content scanner, independent of the write-approval gate.
- Conditional activation example (v0.23.1): a curl-based search skill declaring `fallback_for_toolsets: [web]` stays hidden while the web toolset is available and appears only when it is disabled (the v0.22.2 example used the built-in `duckduckgo-search` skill).
- Vendor skill repos listed in v0.23.1 as install sources and `trusted`: `wandb/skills`, `qdrant/skills`, `pinecone-io/skills`, `makenotion/skills`, `Airtable/skills`, `Shopify/Shopify-AI-Toolkit`. Official optional skill identifiers are now exemplified by `official/security/1password` and `official/mcp/fastmcp`.
- v1.1.1: Hermes refuses the `skills.sh` directory and ClawHub for search, browse, install, inspect, snapshot import, agent lookup and update checks; previously installed skills keep working. Install by the plain GitHub `owner/repo/skill` identifier.
- v1.1.1: a reviewed revocation list blocks installing, updating and loading listed skills (`--force` / `--yes` do not override); installed ones are disabled, not deleted, and `hermes skills uninstall <name>` removes them. The list ships with Hermes and is also fetched online (cache `~/.hermes/cache/revoked-skills.json`). If a revoked skill ever ran, treat the computer as compromised and rotate passwords and API keys from a clean device.
- Source: https://hermesagent.com/docs/user-guide/features/skills (pinned to v1.0.3, retrieved 2026-12-13; example skill names updated to v1.0.8, 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)
- v1.0.3: the official `hermes skills reset` examples use `himalaya` instead of `google-workspace` (v1.0.2 used `google-workspace`), because `google-workspace` is no longer a bundled skill in v1.0.3 (it moved to the optional skills; `hermes skills install official/productivity/google-workspace`). The reset commands themselves are unchanged. The `/skills reset himalaya` slash form is the same command in chat.

### v1.0.8 additions

- `skills.index_desc_limit` (default 60, range 60-1024) limits each skill's description in the model's index; it does not truncate the skill's instructions.

## Related

- [Context Files](./context-files.md)
- [MCP](./mcp.md)
