---
source: https://antigravity.google/docs/migration/workflows-to-skills
---

# Migrate from workflows to skills

Migrate legacy Antigravity workflows to standard Agent skills with `/migrate-workflows` (Antigravity App 2.12.0 or later) or by hand.

## Signature / Usage

Workflows are deprecated, and a new workflows system is on the way (Dynamic Workflows, `/docs/dynamic-workflows`: the agent writes and runs a Python script that orchestrates many agents across parallel and sequential phases). Current workflows keep working for now.

### Automatic migration

The `/migrate-workflows` command is available only in the Antigravity App 2.12.0 and later, not in the Antigravity CLI or the Antigravity IDE.

```prompt
/migrate-workflows
```

The agent:

- Scans both global (`~/.gemini/config/global_workflows/` and `~/.gemini/config/workflows/`) and workspace-level (`.agents/workflows/`) directories.
- Parses each workflow's YAML frontmatter and body.
- Scaffolds `~/.gemini/config/skills/<workflow-name>/SKILL.md` (for global workflows) or `.agents/skills/<workflow-name>/SKILL.md` (for workspace workflows) with compliant metadata.
- Archives original workflow files by appending `.bak` (for example, `deploy.md` becomes `deploy.md.bak`).
- Immediately activates the new skills for slash commands and autonomous agent usage.

### Manual migration guide

1. Create the skill directory.

Workspace skill:

```bash
mkdir -p .agents/skills/deploy-staging
```

Global skill:

```bash
mkdir -p ~/.gemini/config/skills/deploy-staging
```

2. Create and populate `SKILL.md` by moving the workflow file:

```bash
mv .agents/workflows/deploy-staging.md .agents/skills/deploy-staging/SKILL.md
```

3. Standardize the YAML frontmatter. Ensure `SKILL.md` begins with `name` and `description`; the description should clearly explain what the skill does and when the agent should use it:

```yaml
---
name: deploy-staging
description: Deploys the current project build to the staging preview environment on App Engine. Use when testing staging releases or verifying PR previews.
---

# Deploy Staging

Follow these instructions to deploy the current build to staging...
```

4. (Optional) Extract scripts and resources into subdirectories to keep `SKILL.md` lean:

```text
.agents/skills/deploy-staging/
├── SKILL.md
├── scripts/
│   └── deploy.sh
└── references/
    └── staging-endpoints.json
```

In `SKILL.md`, instruct the agent to run or inspect those files when needed rather than duplicating them in the prompt.

5. Verify the migrated skill by invoking it in the Antigravity App:

```prompt
/deploy-staging
```

### Before and after example

Before (legacy monolithic workflow):

```markdown
---
name: build-and-test
description: Run test suites and verify build
---

Run the following checks sequentially:
1. First run `npm run check` to verify TypeScript and template integrity.
2. Next execute `npm run test` for unit tests.
3. If tests pass, run `npm run build` and report the generated bundle size.
```

After (modular agent skill package):

```text
.agents/skills/build-and-test/
├── SKILL.md
└── scripts/
    └── verify-bundle.js
```

````markdown
---
name: build-and-test
description: Runs full validation suite including TypeScript checks, unit tests, and production build verification. Use before submitting changes.
---

# Build and Test Suite

Execute the project verification pipeline:

1. **Type & Template Diagnostics**:
   ```bash
   npm run check
   ```

2. **Unit Tests**:
   ```bash
   npm run test
   ```

3. **Production Build & Bundle Size Analysis**:
   ```bash
   npm run build
   node scripts/verify-bundle.js
   ```
````

## Options / Props

| Feature | Legacy Workflows (`.md`) | Agent Skills (`SKILL.md`) |
| --- | --- | --- |
| Specification | Proprietary Antigravity format | Open Agent Skills Standard (agentskills.io) |
| Structure | Single standalone `.md` file | Directory bundle (`<skill-name>/SKILL.md` + assets) |
| Workspace Path | `.agents/workflows/<name>.md` | `.agents/skills/<name>/SKILL.md` |
| Global Path | `~/.gemini/config/global_workflows/<name>.md` | `~/.gemini/config/skills/<name>/SKILL.md` |
| Context Loading | Entire file loaded into prompt | Progressive: metadata indexed upfront; body loaded on demand |
| Bundled Assets | Not supported (everything must fit in one prompt) | Supported (`scripts/`, `references/`, `examples/`) |
| Slash Commands | Supported (`/<workflow-name>`) | Supported (`/<skill-name>`) |
| Autonomous Discovery | Supported | Supported (enhanced semantic matching using description) |
| File Size Limit | 12,000 characters | Unrestricted bundle; modular multi-file architecture |

## Notes

- Source: https://antigravity.google/docs/migration/workflows-to-skills (retrieved 2026-12-07)
- In May 2026, Antigravity adopted the open industry standard for Agent Skills (agentskills.io). Benefits listed by the docs: progressive context loading (only name and description loaded upfront), multi-file directory bundling, an open ecosystem standard, and subagent integration (skills can define specialized system prompts, specify tool requirements, and delegate subtasks to custom subagents).
- Skills take precedence over legacy workflows: if both `.agents/skills/deploy/` and `.agents/workflows/deploy.md` exist, Antigravity executes the skill.
- Your current workflows keep working for now; a new workflows system is on the way, along with instructions for moving to it. Any skill in `.agents/skills/<name>/` or `~/.gemini/config/skills/<name>/` can be invoked with `/<name>`. Global skills belong in `~/.gemini/config/skills/<skill-name>/SKILL.md` to be available across all workspaces.
- Antigravity's workspace skill path `.agents/skills/` is the same directory name that `npx skills add` uses for Codex / OpenCode installs in this repository's distribution; Antigravity's skills are its own feature and unrelated to Claude Code's Agent Skills (anthropic-claude-code-extend skill) or OpenAI Codex's skills (openai-codex skill) beyond sharing the SKILL.md standard.

## Related

- [import-from-claude-code.md](./import-from-claude-code.md)
- [import-from-codex.md](./import-from-codex.md)
