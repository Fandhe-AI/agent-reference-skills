# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Repository Is

A collection of Claude Code **skills** (reference documentation distilled from official library/framework docs into structured markdown) and **agent definitions** for creating new skills. Skills are installed into projects via the [vercel-labs/skills](https://github.com/vercel-labs/skills) CLI (`npx skills add`).

All skill descriptions and the agent definition are written in **Japanese**, while the reference content itself is in the **source language of the official docs** (typically English).

## Installation

```bash
# List available skills
npx skills add <owner>/<repo> --list

# Add specific skills to a project
npx skills add <owner>/<repo> --skill vitest --skill zod

# Add all skills to all detected agents (= --skill '*' --agent '*' -y)
npx skills add <owner>/<repo> --all

# Target specific agents (Claude Code / Codex / OpenCode; Hermes Agent / Gemini CLI / Muse Code read .agents/skills too)
npx skills add <owner>/<repo> --skill vitest -a claude-code -a codex -a opencode

# Add globally (available across all projects)
npx skills add <owner>/<repo> --skill react-router -g
```

Layout (measured with `npx skills` + codex-cli 0.164.0 / opencode v2.2.7): `-a codex` / `-a opencode` place the skill in `.agents/skills/<name>/` (read by both tools; Codex reads only `.agents/skills/`, OpenCode also reads `.claude/skills/`). Combined with `-a claude-code`, `.claude/skills/<name>` becomes a symlink into `.agents/skills/<name>/`; `-a claude-code` alone places it in `.claude/skills/<name>/`. Use `--copy` for file copies. Codex truncates each skill's description by install count (≈270 chars at 10 skills, ≈200 at 20, ≈160 at 50), measured with Codex's 4 built-in skills listed; values vary with the model's context window and other installed skills — so install only the skills a project needs (see README). Hermes Agent / Gemini CLI / Muse Code are installed via `-a codex`: `-a codex` (`.agents/skills/`) is read by Gemini CLI and Hermes Agent (measured with Gemini CLI 0.41.2 / Hermes Agent v1.0.3) and, per its docs, by Muse Code. Gemini CLI needs the folder trusted, Hermes Agent needs `hermes skills trust` and must not be combined with `-a hermes-agent` in the same repo (the same name in both `.agents/skills` and `.hermes/skills` makes both disappear from the list, with no warning), and Muse Code needs the workspace trusted (docs only, not measured). See README.

## Repository Structure

```text
.claude/
  settings.json              ← SessionStart hook reminding the core rules
  agents/                    ← Purpose-specific sub-agents (see "Agents & Delegation")
    research/
      reference-researcher.md     ← Crawl official docs → write references (sonnet)
      reference-updater.md        ← Diff existing skill vs latest docs, update (sonnet)
      skill-coverage-analyzer.md  ← Cross-skill gap analysis, propose additions (opus, read-only)
    author/
      skill-author.md             ← Author SKILL.md (frontmatter, tree, mapping table) (sonnet)
      description-optimizer.md     ← Optimize the `description` for hit-rate & length (sonnet)
      readme-indexer.md           ← Regenerate README index tables (haiku)
      sample-curator.md           ← Curate working samples into samples/ (sonnet)
      script-collector.md         ← Collect runnable commands into scripts/ (sonnet)
    quality/
      skill-structure-validator.md ← Structural integrity check (haiku, read-only)
      reference-linter.md          ← Per-file template & frontmatter lint (haiku, read-only)
      plan-verifier.md            ← Plan completion verification (sonnet, read-only)
  rules/
    delegation.md            ← Main delegates to sub-agents; task→agent map
    skill-anatomy.md         ← Skill layout, SKILL.md structure, content types
    reference-template.md    ← Per-page template & README index format
    description-style.md     ← Hit-rate/length rules, YAML `#` pitfall
    japanese-style.md        ← Japanese writing style
    dotclaude-via-temp.md    ← Write to _/dotclaude/ then mv to .claude/
    delegation-impl.md       ← Create/edit-phase delegation map (adjusted to this repo's agents)
    agent-authoring.md       ← Agent file authoring conventions
    conventional-commits.md  ← Conventional Commits detailed conventions
    security.md              ← OWASP Top 10 / secret-detection checklist
    verification.md          ← Completion gate (evidence-based completion claims)
    debugging.md             ← Root-cause debugging conventions
    code-comment-style.md    ← Code comment / doc-comment conventions
    github-actions.md        ← GitHub Actions キャッシュ方針 (save on main push only; hash the root lockfile only)
    skill-update-pitfalls.md ← スキル更新で AI レビューが繰り返し指摘する型 (書式 / 内容 / 取得と委譲 / PR 運用)
  skills/                    ← Workflow skills for this repo's own development
    create-skill/            ← /create-skill — orchestrate new-skill creation
    update-skill/            ← /update-skill — refresh a skill against latest docs
    create-commit/           ← Conventional Commits
    create-pr/               ← PR creation
    create-issue/            ← Issue creation (sub-issues)
    create-issue-tree/       ← Phase-split issue tree creation
    update-issue-tree/       ← Issue tree audit & refresh
    create-plan/             ← Implementation planning
    implement-issue/         ← Issue implementation
    implement-issue-tree/    ← Parallel worktree implementation of an issue tree
    implement-review/        ← Code review
    implement-review-pr/     ← PR review
    update-docs/             ← CLAUDE.md update
    init-claude/             ← Bootstrap .claude/ into a target repo
    update-claude/           ← Audit & extend an existing .claude/ setup
    project-init/            ← GitHub Project v2 setup
    project-add-items/       ← Bulk-create project items
    project-create-issues/   ← Convert draft items into issues
    project-update-items/    ← Bulk-update project item fields
    project-view-status/     ← Project progress report
    project-sync-issues/     ← Issue/PR ↔ project status sync
    project-archive-done/    ← Archive completed project items
    contribute-skill/        ← Contribute a local skill to an upstream repo via PR
    sync-skills-lock/        ← Sync skills-lock.json computedHash with upstream
skills/
  <library-name>/
    SKILL.md                 ← Entry point with YAML frontmatter (name, description, user-invocable)
    references/              ← API reference distilled from official docs
      <category>/
        README.md            ← Index table linking to individual pages
        <page>.md            ← Individual API/concept reference
    samples/                 ← (optional) Working examples for Claude's operation reference
      README.md              ← Index table
      <use-case>.md          ← One use-case per file
    scripts/                 ← (optional) Runnable command collections (install/CLI/test/...)
      README.md              ← Index table
      <category>.md          ← Commands grouped by purpose
    rules/                   ← (optional) Enforcement rules (e.g., feature-sliced-design)
docs/                        ← Operational notes (not distributed, not always loaded)
  skill-conventions/         ← Per-skill / per-family conventions moved out of CLAUDE.md (read before touching that skill; see Conventions)
```

**Two kinds of skills exist:**

- `skills/` — Library/framework reference skills, distributed via `npx skills add`
- `.claude/skills/` — Workflow skills for this repo's own development (not distributed). Each one carries `metadata.internal: "true"` in its frontmatter so the skills CLI hides it from `--list` and `--all`; add the same key to any new workflow skill

## Agents & Delegation

The main agent stays focused on **dialogue, planning, delegation, and reporting**. Every token-heavy task (doc research, reference authoring, SKILL.md creation, validation, lint, coverage analysis) is delegated to a purpose-specific sub-agent. See `.claude/rules/delegation.md` for the full policy and the task→agent map.

**Model strategy:** `opus` = cross-skill analysis only (cost-gated, e.g. coverage analysis) / `sonnet` = research, authoring, verification / `haiku` = judgment-free mechanical checks & indexing.

| Category | Agent | Model | Role |
|----------|-------|-------|------|
| research | `reference-researcher` | sonnet | Crawl official docs → write `references/` (parallel per scope) |
| research | `reference-updater` | sonnet | Diff a skill against latest docs; `check` or `apply` |
| research | `skill-coverage-analyzer` | opus | Read-only gap analysis; propose new/under-covered skills |
| author | `skill-author` | sonnet | Author/update `SKILL.md` after references exist |
| author | `description-optimizer` | sonnet | Optimize the `description` field only |
| author | `readme-indexer` | haiku | Regenerate a category's README index table |
| author | `sample-curator` | sonnet | Curate working examples into `samples/` |
| author | `script-collector` | sonnet | Collect runnable commands into `scripts/` |
| quality | `skill-structure-validator` | haiku | Read-only structural integrity check |
| quality | `reference-linter` | haiku | Read-only per-file template & frontmatter lint |
| quality | `plan-verifier` | sonnet | Read-only plan-completion verification |

Read-only agents (`skill-coverage-analyzer`, `skill-structure-validator`, `reference-linter`, `plan-verifier`) have no Write/Edit/Bash — they report and hand back.

## Rules

`.claude/rules/` holds enforceable conventions, referenced from CLAUDE.md and each agent's `## 参照ルール`.

| Rule | Scope | Purpose |
|------|-------|---------|
| `delegation.md` | all | Main delegates; do/don't lists; task→agent map; model strategy |
| `skill-anatomy.md` | `skills/**` | Directory layout, SKILL.md structure, content types |
| `reference-template.md` | `skills/**/*.md` | Per-page template & README index format |
| `description-style.md` | authoring agents | Hit-rate/length rules; YAML `#` comment pitfall |
| `japanese-style.md` | all agents | Japanese writing style |
| `dotclaude-via-temp.md` | `.claude/**` | Stage in `_/dotclaude/`, then `mv` into `.claude/` |
| `delegation-impl.md` | create/edit work | Delegation map for the create/edit phase, adjusted to this repo's agents |
| `agent-authoring.md` | `.claude/agents/**` | Agent file format, model criteria, minimal tool permissions |
| `conventional-commits.md` | commit/PR skills | Conventional Commits detailed conventions (`--no-verify` forbidden) |
| `security.md` | commit/PR/review work | OWASP Top 10 checklist, hardcoded-secret detection |
| `verification.md` | side-effecting skills/agents | Completion gate — no completion claims without evidence; 5-step verification |
| `debugging.md` | implementation work | Root-cause-first debugging; escalate after 3 failed fixes |
| `code-comment-style.md` | implementation work / author agents | Code comment & documentation comment conventions |
| `github-actions.md` | `.github/workflows/**`, lockfiles under `skills/**` | GitHub Actions キャッシュ方針: 10GB limit & $0 budget, measure before adding, save on main push only, hash the root lockfile only, PR checklist, impact of distributed sample lockfiles on consumers' cache keys |
| `skill-update-pitfalls.md` | `skills/**`, `.claude/skills/update-skill/**`（`paths:` で限定ロード）。`/update-skill` work, skill update PRs | スキル更新で Codex が繰り返し指摘した型の集約（書式 / 内容 / 取得と委譲 / PR 運用）。skills/ を読まない PR 運用だけの作業では自動ロードされないため、必要なら明示的に読む |

## Current Skills (208)

amd-rocm, android-architecture, android-background-work, android-build-gradle, android-compose-components, android-compose-graphics-animation, android-compose-ui, android-data, android-media-camera, android-navigation, android-platform-core, android-testing, android-wear, anthropic-admin-platform, anthropic-agent-sdk, anthropic-api-core, anthropic-api-tools-mcp, anthropic-claude-code, anthropic-claude-code-admin, anthropic-claude-code-deploy, anthropic-claude-code-extend, anthropic-claude-code-surfaces, anthropic-managed-agents, anthropic-models-sdks, anthropic-prompt-eval, apple-app-intents, apple-app-services, apple-appkit, apple-data, apple-distribution, apple-graphics, apple-intelligence, apple-media, apple-ml, apple-silicon, apple-spatial, apple-swift, apple-swiftui, apple-uikit, ark-ui, aws-cdk, aws-cli, aws-cloudformation, aws-cognito, aws-dynamodb, aws-ec2-compute, aws-iam, aws-lambda, aws-s3, aws-sdk-js, aws-sdk-python, aws-sdk-rust, aws-services-index, better-auth, biome, blender, bullmq, cadquery, chakra-ui, cloudflare-agents, cloudflare-ai, cloudflare-pages, cloudflare-sandbox-containers, cloudflare-stateful, cloudflare-storage, cloudflare-workers, cloudflare-wrangler, commitlint, dayjs, dgx-spark, docker, driverjs, drizzle, editorconfig, electron, ergogen, expo, fandhe-ai, fandhe-backend, fandhe-db, fandhe-frontend, fastify, feature-sliced-design, figma, flutter, gcp-agent-platform, gcp-agent-platform-ml, gcp-agent-search, gcp-ai-apis, gcp-api-management, gcp-apigee, gcp-apigee-ops, gcp-architecture, gcp-bigquery, gcp-cli, gcp-client-libraries, gcp-compute, gcp-data-pipelines, gcp-databases-nosql, gcp-databases-relational, gcp-devops, gcp-dialogflow, gcp-foundation, gcp-gemini-enterprise-cx, gcp-gke, gcp-hybrid-migration, gcp-iac, gcp-integration, gcp-knowledge-catalog, gcp-load-balancing, gcp-media-apis, gcp-messaging-workflows, gcp-networking, gcp-observability, gcp-run, gcp-sap, gcp-sap-apps, gcp-sdp-fraud-defense, gcp-security, gcp-security-compliance, gcp-services-index, gcp-storage, gcp-vmware-engine, github-docs, go-echo, google-antigravity, google-gemini-api, google-gemini-cli, gws, hermes-agent, hono, inngest, kicad, knip, kotlin, kotlin-multiplatform, kubb, lefthook, make, mcp-spec, meta-muse-code, motion, mssql, nextjs-app, nuqs, nvidia-cuda, nvidia-sync, openai-agents, openai-api-core, openai-apps-sdk, openai-codex, openai-evals-tuning, openai-images-video, openai-platform-ops, openai-realtime-audio, opencode-build, opencode-console, opencode-usage, pino, playwright, proxmox-ve, react, react-flow, react-hook-form, react-native, react-router, react-three-fiber, rive, rust, shadcn-ui, storybook, stripe, supabase, syncpack, tailwindcss, tanstack-query, tanstack-router, tanstack-start, tanstack-table, tanstack-virtual, tauri, theatrejs, threejs, tsdoc, turborepo, typedoc, typescript, upstash, uv, vercel, vercel-ai-sdk, vite, vitest, windows-ai, windows-app-sdk, windows-data-storage, windows-design, windows-graphics-media, windows-interop-modernize, windows-packaging-publish, windows-platform-integration, windows-testing-performance, windows-winui-controls, windows-winui-ui, xai-grok-api, xai-grok-build, zmk, zod

## Conventions

The authoritative, enforceable versions of these live in `.claude/rules/` (`reference-template.md`, `description-style.md`, `japanese-style.md`); the summary below is for quick orientation.

- **Individual reference files** follow a consistent template: `# Name` → `## Signature / Usage` → `## Options / Props` (table) → `## Notes` → `## Related`
- **README.md** files per category are simple index tables: `| Name | Description | Path |`
- Empty sections are omitted; code examples are kept to one minimal snippet
- Skills with `rules/` directories (like `feature-sliced-design`) separate "what it is" (references) from "how to enforce it" (rules)
- The `tsdoc` skill is a guideline/template skill rather than an API reference — it has no `references/` subdirectory and embeds all content directly in `SKILL.md`
- **スキル・ファミリー個別の規約は `docs/skill-conventions/` に移した**（常時ロードを減らすため。内容は逐語で、削っていない）。`skills/<name>/` を作成・更新・レビューする前に、`docs/skill-conventions/README.md` の索引で該当スキルのファイルを読むこと。収録範囲・版 pin・取得方法・同名 API の棲み分け（統合禁止）・生成器の規則・改名の経緯・原文言語の例外はそこにだけ書いてある。AGENTS.md が指す「CLAUDE.md Conventions」の個別規約もそこにある。
- **取得の定石（要約）**: WebFetch の要約器は長いページを畳み、切断・パラフレーズ・幻覚を起こす。verbatim 転記の根拠にせず、`.md` twin や raw ソースを `curl -sL -o` で scratchpad に保存して Read の行範囲で読む。一括取得はせず、narrow verbatim で取る。実例と例外は `docs/skill-conventions/` の各ファイルと `.claude/rules/skill-update-pitfalls.md`。

- 個別ページに fenced code を最低 1 つ置く規則（`.claude/rules/skill-update-pitfalls.md`）の例外は `gcp-architecture`（Google Cloud Architecture Center と Well-Architected Framework の設計ガイド）のみ。公式ページはほぼ散文で、担当範囲内に借りられる関連コードも無いため、公式ページ自身にコードがある場合だけ原文のまま載せ、コードの捏造・借用はしない（2026-11-30 のユーザー判断。理由はスキルの SKILL.md にも明記し、`_/tools/gcp/check_gcp_skills.py` はこのスキルだけ fenced code の有無を検査しない）
- `aws-*` の機械生成ページ（`api-models-aws` と SAR の Markdown から生成する `references/api/` と `references/iam-actions/`）にも、fence の規則の例外が 2 つある（2026-12-01 のユーザー判断、範囲は `AGENTS.md`）。公式例（`smithy.api#examples`）の無い operation では、モデルの protocol と `http` trait から組んだ要求行（メソッド・URI・`X-Amz-Target`、awsQuery / ec2Query の `Action` / `Version`。値・本文なし）を `Generated example (not in the official docs): ...` 行付きで fence にする。`iam-actions` ページは、サービス自身のドキュメントにポリシー例が無い場合に限り fence を省く。範囲外の生成は `_/tools/aws/tools/check_skills.py` で検出する
- `azure-*` にも fence の規則の例外が 2 つある（2026-12-02 のユーザー判断、範囲は `AGENTS.md`）。Microsoft Learn から転記するガイドページは `gcp-architecture` と同じく、公式ページ自身にコードがある場合だけ載せる（転記対象 15,495 ページ中 6,746 ページにコードが無い）。C# / Java / Go のコードは対象言語外として転記しない。機械生成ページは、REST（`Azure/azure-rest-api-specs` から生成。仕様の `x-ms-examples` は載せない）が仕様から組んだ要求行（メソッド・パス・`api-version`、値・本文なし）を `Generated example (not in the official docs): ...` 行付きで fence にし、組み込みロール（`references/rbac/`）と `azure-services-index` は公式例が無ければ fence を省く。範囲外の生成は `_/tools/azure/tools/check_skills.py` で検出する
- 公式ドキュメントの誤りを直した箇所は、各ページ `## Notes` に英語で根拠付きで記す（新規 20 スキルで確立した運用）。例: `kotlin` は公式例の companion object メンバーの import（`import org.example.MyClass.create`）と `Map` の `entrySet()` を kotlinc 2.4.21 で実測して不可と確認し、コンパイラ挙動に合わせた。`flutter` は `flutter gen-l10n <DIRECTORY>` に位置引数が無いこと（`--project-dir` を使う）と、`cacheWidth` / `cacheHeight` の入れ違いを "corrected from the official docs" として直した。`tauri` は single-instance / window-state の登録位置を `setup()` 内から `Builder::plugin` へ、`expo` は keytool の不要な `sudo` を "Deviation from source" として外し、`docker` は AppArmor テンプレートの保存先の自己矛盾を "Adapted:" として統一した
- 配布スキルは Claude Code に加え Codex / OpenCode（`.agents/skills/`）でも読まれるため、`name` は Agent Skills 標準の `^[a-z0-9]+(-[a-z0-9]+)*$` に従い、各ツールの組み込みスキル ID と衝突させない（OpenCode は同 ID を後勝ちで解決し組み込みを置き換える。Codex は同名スキルをマージしない）。frontmatter は `name` / `description` / `user-invocable` の 3 キーのみとし、Claude Code 固有の `model` 等は書かない（旧 28 スキルにあった `model: sonnet` は自動読み込みのたびにそのターンのモデルを Sonnet へ切り替えるため削除済み）。詳細は `.claude/rules/skill-anatomy.md` と `.claude/rules/description-style.md`（上限 400 字・先頭 160 字に要点）
- Cross-skill relative links (`../../../<other-skill>/...`) must never be used — skills are installed individually via `npx skills add`, so such links always break. Reference the other skill by name in plain text instead
- When editing `.claude/` files, use the `_/dotclaude/` staging pattern (write there first, then `mv` to `.claude/`)

## Skill Anatomy

Every distributable skill has a `SKILL.md` with YAML frontmatter:

```yaml
---
name: <library-name>
description: >
  Japanese description with key APIs/concepts listed
user-invocable: false
---
```

The body contains: a directory tree, a lookup procedure ("探索手順"), and a task→category→README mapping table that covers `references/`, `samples/`, and `scripts/`. See `.claude/rules/skill-anatomy.md`.

**Content types** — three complementary kinds of content (full definitions in `.claude/rules/skill-anatomy.md`):

- `references/` — API reference distilled from official docs ("what it is")
- `samples/` — working examples for Claude's operation reference ("how to use it")
- `scripts/` — runnable command collections ("how to run it")

## Adding a New Skill

Run `/create-skill <library> [base_url]` — it orchestrates the whole flow via delegation, so the main agent never crawls docs itself:

1. (optional) `skill-coverage-analyzer` confirms the skill is worth adding and scopes it
2. `create-plan` writes `_/local-plans/<library>-skill.md`
3. `reference-researcher` runs **in parallel per scope** → `references/`; `sample-curator` → `samples/`; `script-collector` → `scripts/`
4. `skill-author` writes `SKILL.md` (`description` refined by `description-optimizer` if needed)
5. `reference-linter` + `skill-structure-validator` validate; findings are handed back to the relevant agent
6. `update-docs` reflects the new skill into CLAUDE.md

`reference-researcher` takes four parameters: `library`, `base_url`, `scope`, `output_dir`, and never creates `SKILL.md` itself. To refresh an existing skill against the latest docs, run `/update-skill <library> [check|apply]` (driven by `reference-updater`).
