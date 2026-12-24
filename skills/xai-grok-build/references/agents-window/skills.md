---
source: https://docs.grok.com/build/agents-window/skills
---

# Agent skills

Agent Skills is an open standard for extending AI agents with specialized capabilities. A skill is a portable, version-controlled package of domain knowledge and workflows (scripts, templates, references). This page covers the Agents Window; for the Terminal UI see Skills, plugins, and marketplaces in the Terminal UI (https://docs.grok.com/build/features/skills-plugins-marketplaces).

## Signature / Usage

Each skill is a folder containing a `SKILL.md` file:

```text
.agents/
└── skills/
    └── my-skill/
        └── SKILL.md
```

Optional directories:

```text
.agents/
└── skills/
    └── deploy-app/
        ├── SKILL.md
        ├── scripts/
        │   ├── deploy.sh
        │   └── validate.py
        ├── references/
        │   └── REFERENCE.md
        └── assets/
            └── config-template.json
```

`SKILL.md` format:

```text
---
name: my-skill
description: Short description of what this skill does and when to use it.
---

# My Skill

Detailed instructions for the agent.

## When to Use

- Use this skill when...
- This skill is helpful for...

## Instructions

- Step-by-step guidance for the agent
- Domain-specific conventions
- Best practices and patterns
- Use the ask questions tool if you need to clarify requirements with the user
```

Scope a skill to files with `paths`:

```text
---
name: react-component-patterns
description: Conventions for writing React components in this codebase.
paths:
  - "**/*.tsx"
  - "packages/ui/**/*.ts"
---

# React component patterns

...
```

Single comma-separated string:

```text
---
name: python-style
description: Style rules for Python files.
paths: "**/*.py, scripts/**/*.py"
---
```

Use as a Custom Mode:

```text
---
name: tdd
description: Test-driven development playbook for this repo.
icon: beaker
color: green
---
```

Skill with scripts:

```text
---
name: deploy-app
description: Deploy the application to staging or production environments. Use when deploying code or when the user mentions deployment, releases, or environments.
---

# Deploy App

Deploy the application using the provided scripts.

## Usage

Run the deployment script: `scripts/deploy.sh <environment>`

Where `<environment>` is either `staging` or `production`.

## Pre-deployment Validation

Before deploying, run the validation script: `python scripts/validate.py`
```

## Options / Props

### Frontmatter fields

| Field | Required | Description |
|-------|----------|-------------|
| `name` | Yes | Skill identifier. Lowercase letters, numbers, and hyphens only. Must match the parent folder name. |
| `description` | Yes | Describes what the skill does and when to use it. Used by the agent to determine relevance. |
| `paths` | No | Glob patterns that scope the skill to matching files. Accepts a comma-separated string or a list. When set, the skill is only surfaced when the agent works with files that match. |
| `disable-model-invocation` | No | When `true`, the skill is only included when explicitly invoked via `/skill-name`. The agent will not automatically apply it based on context. |
| `icon` | No | Icon shown on the badge when the skill is used as a Custom Mode. Defaults to a lightning icon. |
| `color` | No | Badge color when the skill is used as a Custom Mode. One of `default`, `green`, `cyan`, `blue`, `purple`, `magenta`, `orange`, `yellow`, `red`, or `brand`. |
| `metadata` | No | Arbitrary key-value mapping for additional metadata. |

### Built-in Grok Build skills

| Skill | What it does |
|-------|--------------|
| `/automate` | Creates Grok Build Automations triggered by schedules, Slack messages, GitHub events, and other sources. |
| `/autopilot` | Monitors a pull request and addresses feedback, conflicts, failing checks, and follow-up work. |
| `/canvas` | Creates interactive React artifacts that render alongside the conversation. |
| `/create-hook` | Creates Grok Build hooks and updates `hooks.json` for agent lifecycle events. |
| `/create-rule` | Creates Grok Build rules with the appropriate scope and instructions. |
| `/create-skill` | Creates Agent Skills, including their structure and `SKILL.md` files. |
| `/create-subagent` | Creates custom subagents with focused roles and delegation instructions. |
| `/cursor-blame` | Investigates AI-authored changes and the prompts that produced them. |
| `/loop` | Runs a prompt or skill repeatedly at a specified interval. |
| `/migrate-to-skills` | Converts eligible dynamic rules and slash commands into Agent Skills. |
| `/review` | Selects and runs the appropriate code-review agent. |
| `/review-bugbot` | Reviews code for likely bugs and regressions with Bugbot. |
| `/review-security` | Reviews code for security vulnerabilities with Security Review. |
| `/sdk` | Helps you build applications and integrations with the Grok Build SDK. |
| `/shell` | Runs the provided text as a literal shell command. |
| `/split-to-prs` | Splits large changes into smaller pull requests. |
| `/update-cursor-settings` | Finds and updates the appropriate Grok Build or VS Code setting. |

### Where each surface looks for skills

| | Agents Window | Terminal UI |
|---|---|---|
| Project | `.agents/skills/` and `.cursor/skills/` | `./.grok/skills/`, plugin skills, and `[skills] paths` |
| User | `~/.agents/skills/` and `~/.cursor/skills/` | `~/.grok/skills/` and `~/.agents/skills/` |

### Skill locations

| Location | Scope |
|----------|-------|
| `.agents/skills/` | Project-level |
| `.cursor/skills/` | Project-level |
| `~/.agents/skills/` | User-level (global) on the local machine |
| `~/.cursor/skills/` | User-level (global) on the local machine |

### Optional directories

| Directory | Purpose |
|-----------|---------|
| `scripts/` | Executable code that agents can run |
| `references/` | Additional documentation loaded on demand |
| `assets/` | Static resources like templates, images, or data files |

## Notes

- Grok Build discovers skills at start. Skills can be invoked by typing `/` in Agent chat; that attaches the skill to one message. To keep a skill on for the whole session, use it as a Custom Mode with `Option+Enter` / `Alt+Enter` (Mac) or `Alt+Enter` (Windows).
- `~/.agents/skills/` is the only directory both surfaces read. For compatibility Grok Build also loads skills from `.claude/skills/`, `.codex/skills/`, `~/.claude/skills/`, and `~/.codex/skills/`.
- User-level skills in `~/.cursor/skills/` stay on your machine until synced for Cloud Agents or published to your team. Grok Build does not copy `~/.agents/skills/` or unsynced local skills to Cloud Agents or Agents Window remote SSH sessions. A self-hosted worker also reads the skill folders in its own home folder; skills in the worker's `~/.cursor/skills/` appear in the `/` menu, those in `~/.agents/skills/` don't.
- Nested skill directories: Grok Build walks the skills root recursively and picks up any `SKILL.md`; the category folder is purely organizational and the skill's identity comes from the folder containing `SKILL.md`. A `.cursor/skills/` (or `.agents/skills/`) folder anywhere inside the repository is picked up; skills in nested project directories are automatically scoped to files inside that directory (no `paths` needed).
- The legacy `globs` field is still accepted as a fallback; new skills should use `paths`. In Cloud Agents, a skill whose `SKILL.md` can't be read, has frontmatter that doesn't parse, or has no `description` shows a warning in the run.
- Icons come from Grok Build's icon set (for example `code`, `terminal`, `bug`, `git-branch`, `book-open`, `beaker`, `shield`, `rocket`); unrecognized icons or colors fall back to the default badge.
- View discovered skills in **Customize** > **Skills**. Scripts can be in any executable language; reference them with relative paths from the skill root and make them self-contained with helpful error messages.
- Use personal skills with Cloud Agents: turn on **Sync Skills for Cloud Agents** under **Settings → Agents** (Context and Tools) and confirm, or start a sync from **Customize → Skills**. Confirming moves the contents of `~/.cursor/skills/` into synced storage. Only `~/.cursor/skills/` syncs; synced skills stay private to you, load in Cloud Agents you start yourself (hosted VMs and self-hosted workers) but not in Automation runs (add the skill to the repository's `.cursor/skills/` instead). Turn the setting off to move skills back to your machine. On Teams and Enterprise plans, admins can disable sync for the team in Team Settings > **Security & Identity**; when on, each member still chooses. Publishing to the team marketplace is different from sync.
- Installing skills from a repository: package them in a plugin and publish through a marketplace (**From GitHub Repository** in Customize, needing `.cursor-plugin/marketplace.json`, or a team marketplace).
- Migration: the built-in `/migrate-to-skills` skill (introduced in 2.4) converts dynamic rules (`alwaysApply: false` or undefined, no `globs`) to standard skills and user- and workspace-level slash commands to skills with `disable-model-invocation: true`. Rules with `alwaysApply: true` or specific `globs`, and user rules, are not migrated. Review the result in `.cursor/skills/`.
- Learn more: https://agentskills.io. The source text still contains Cursor names and paths (`.cursor/skills/`, `/cursor-blame`, `/update-cursor-settings`).
- Distinct from Claude Code Agent Skills, OpenAI Codex skills, and OpenCode skills; this page describes Grok Build skills only, although the format follows the same open Agent Skills standard.
- Source: https://docs.grok.com/build/agents-window/skills (retrieved 2026-12-07)

## Related

- [Prompting](./prompting.md)
- [Rules](./rules.md)
- [Plugins](./plugins.md)
- [Canvas](./canvas.md)
