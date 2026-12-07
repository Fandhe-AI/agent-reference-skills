---
source: https://geminicli.com/docs/cli/tutorials/skills-getting-started
---

# Get started with Agent Skills

Create a first Agent Skill (an API Auditor with a bundled script), verify discovery with `/skills list`, activate it, and manage skills with `gemini skills`.

## Signature / Usage

Create the directory structure (macOS/Linux):

```bash
mkdir -p .gemini/skills/api-auditor/scripts
```

Windows (PowerShell):

```powershell
New-Item -ItemType Directory -Force -Path ".gemini\skills\api-auditor\scripts"
```

Create `.gemini/skills/api-auditor/SKILL.md`:

```markdown
---
name: api-auditor
description:
  Expertise in auditing and testing API endpoints. Use when the user asks to
  "check", "test", or "audit" a URL or API.
---

# API Auditor Instructions

You act as a QA engineer specialized in API reliability. When this skill is
active, you MUST:

1.  **Audit**: Use the bundled `scripts/audit.js` utility to check the status of
    the provided URL.
2.  **Report**: Analyze the output (status codes, latency) and explain any
    failures in plain English.
3.  **Secure**: Remind the user if they are testing a sensitive endpoint without
    an `https://` protocol.
```

Create `.gemini/skills/api-auditor/scripts/audit.js`:

```javascript
// .gemini/skills/api-auditor/scripts/audit.js
const url = process.argv[2];

if (!url) {
  console.error('Usage: node audit.js <url>');
  process.exit(1);
}

console.log(`Auditing ${url}...`);
fetch(url, { method: 'HEAD' })
  .then((r) => console.log(`Result: Success (Status ${r.status})`))
  .catch((e) => console.error(`Result: Failed (${e.message})`));
```

Verify discovery in an interactive session:

Adapted (not in the official docs): the fence language is changed from bash to text because these lines are typed into the interactive Gemini CLI session, not a shell.

```text
/skills list
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `gemini skills install <url-or-path>` | command | Install a skill |
| `gemini skills link <path>` | command | Link a skill (useful for local development) |
| `gemini skills uninstall <name>` | command | Uninstall a skill |
| `/skills reload` | slash command | Refresh the list without restarting the session |

## Notes

- Source inconsistency: this tutorial says to run `/trust`, while the commands reference ([slash-commands-management.md](../reference/slash-commands-management.md)) and the trusted folders page change folder trust with `/permissions trust [<directory-path>]` and do not list `/trust`. Use `/permissions trust` if `/trust` is not available.
- A skill is a directory containing a `SKILL.md` file plus subdirectories with reference materials or scripts.
- Gemini CLI discovers skills in the `.gemini/skills` directory (as well as the `.agents/skills` alias).
- Activation: the user asks a matching question (for example "Can you audit https://google.com"); Gemini matches the `description`, calls the `activate_skill` tool, shows a confirmation prompt (type **y**), then uses `run_shell_command` to run `node .gemini/skills/api-auditor/scripts/audit.js https://google.com`.
- Built-in `skill-creator` skill: ask Gemini "Create a new skill called 'api-auditor' that tests if URLs are responding." to have the directory structure and boilerplate created.
- If a skill does not appear in `/skills list`:
  1. Workspace skills under `<workspace>/.gemini/skills/` load only when the workspace folder is trusted. Run `/trust` and restart if needed. `~/.gemini/skills/` (user scope) is not affected by trust.
  2. `SKILL.md` is discovered at the root of the skills directory (`.gemini/skills/SKILL.md`) or one directory deep (`.gemini/skills/<skill-name>/SKILL.md`). Files nested deeper are not discovered.
  3. The filename must be exactly `SKILL.md` (case matters on case-sensitive filesystems).
  4. Frontmatter must include both `name:` and `description:` and must be the first thing in the file; a `SKILL.md` is silently skipped if either field is missing, the `---` delimiters are absent, or any text (an H1 title, a comment, even a blank line) precedes the opening `---`.
  5. The skill name comes from the `name:` field, not the directory name. The characters `: \ / < > * ? " |` in the name are replaced with `-`.
- Gemini CLI Agent Skills are a separate system from Claude Code Agent Skills (anthropic-claude-code-extend), OpenAI Codex skills (openai-codex) and OpenCode skills (opencode-usage), although the `.agents/skills` alias path is shared by several tools.
- Adapted from the official docs: the fence language of the in-session slash command / `@` prompt examples on this page is changed from `bash` to `text` because they are typed into the interactive Gemini CLI session, not a shell.
- Source: https://geminicli.com/docs/cli/tutorials/skills-getting-started (v0.72.1)

## Related

- [memory-management.md](./memory-management.md)
- [plan-mode-steering.md](./plan-mode-steering.md)
