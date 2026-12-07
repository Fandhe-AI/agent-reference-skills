---
source: https://geminicli.com/docs/cli/creating-skills
---

# Creating Agent Skills

Create a skill with the built-in `skill-creator` or manually with a `SKILL.md` and optional `scripts/`, `references/`, `assets/`.

## Signature / Usage

```bash
mkdir -p .gemini/skills/code-reviewer/scripts
```

```powershell
New-Item -ItemType Directory -Force -Path ".gemini\skills\code-reviewer\scripts"
```

`.gemini/skills/code-reviewer/SKILL.md`:

```markdown
---
name: code-reviewer
description:
  Expertise in reviewing code changes for correctness, security, and style. Use
  when the user asks to "review" their code or a PR.
---

# Code Reviewer Instructions

You act as a senior software engineer specialized in code quality. When this
skill is active, you MUST:

1.  **Analyze**: Review the provided code for logical errors, security
    vulnerabilities, and style violations.
2.  **Review**: Use the bundled `scripts/review.js` utility to perform an
    automated check.
3.  **Feedback**: Provide constructive feedback, clearly distinguishing between
    critical issues and minor improvements.
```

`.gemini/skills/code-reviewer/scripts/review.js`:

```javascript
// .gemini/skills/code-reviewer/scripts/review.js
const file = process.argv[2];

if (!file) {
  console.error('Usage: node review.js <file>');
  process.exit(1);
}

console.log(`Reviewing ${file}...`);
// Simple mock review logic
setTimeout(() => {
  console.log(`Result: Success (No major issues found in ${file})`);
}, 500);
```

Verify the skill is loaded:

Adapted (not in the official docs): the fence language is changed from bash to text because these lines are typed into the interactive Gemini CLI session, not a shell.

```text
/skills
```

Link a skill under development:

```bash
gemini skills link .
```

Skill structure:

```text
my-skill/
├── SKILL.md       (Required) Instructions and metadata
├── scripts/       (Optional) Executable scripts
├── references/    (Optional) Static documentation
└── assets/        (Optional) Templates and other resources
```

## Options / Props

| Frontmatter key | Description |
| --- | --- |
| `name` | A unique identifier for the skill. This should match the directory name. |
| `description` | CRITICAL. How Gemini decides when to use the skill. Be specific about the tasks it handles and the keywords that should trigger it. |

Creation scripts (found in the core package):

| Purpose | Command |
| --- | --- |
| Initialize | `node scripts/init_skill.cjs <name> --path <dir>` |
| Validate | `node scripts/validate_skill.cjs <path/to/skill>` |
| Package | `node scripts/package_skill.cjs <path/to/skill>` (Creates a `.skill` zip file) |

## Notes

- Quickstart: ask Gemini CLI to create a skill (for example, "Create a new skill called 'code-reviewer' that analyzes local files for common errors and style violations."). The built-in `skill-creator` meta-skill generates the directory, a `SKILL.md` with `name` and `description` frontmatter, and the `scripts/`, `references/`, `assets/` directories; the new skill is found in `.gemini/skills/code-reviewer/`.
- Test: start a new session and ask "Can you review index.js"; Gemini asks permission to activate the skill, then runs `node .gemini/skills/code-reviewer/scripts/review.js index.js`.
- Share: commit to `.gemini/skills/` in your project repository; bundle within a Gemini CLI extension; or share as a standalone Git repo installed with `gemini skills install <url>`.
- Only `SKILL.md` is required. When a skill is activated, the model is granted access to the entire directory.
- Discovery tiers (ascending precedence): Built-in (pre-approved), Extension, User (`~/.gemini/skills/` or `~/.agents/skills/`), Workspace (`.gemini/skills/` or `.agents/skills/`). `.agents/skills` is an alias compatible with other tools following the Agent Skills standard.
- Gemini CLI's Agent Skills are a separate implementation from Claude Code Agent Skills (anthropic-claude-code-extend), OpenAI Codex skills (openai-codex), OpenCode skills (opencode-usage), and Google Antigravity skills.
- Adapted from the official docs: the fence language of the in-session slash command / `@` prompt examples on this page is changed from `bash` to `text` because they are typed into the interactive Gemini CLI session, not a shell.
- Source: https://geminicli.com/docs/cli/creating-skills (v0.72.1, retrieved 2026-12-07)

## Related

- [agent-skills-overview.md](./agent-skills-overview.md)
- [agent-skills-best-practices.md](./agent-skills-best-practices.md)
- [agent-skills-management.md](./agent-skills-management.md)
