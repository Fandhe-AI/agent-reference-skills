---
source: https://geminicli.com/docs/cli/tutorials/skills-getting-started
---

# Create an Agent Skill

Create a workspace Agent Skill with a bundled script and verify that Gemini CLI discovers it.

## Signature / Usage

```bash
mkdir -p .gemini/skills/api-auditor/scripts
```

`.gemini/skills/api-auditor/SKILL.md`:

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

`.gemini/skills/api-auditor/scripts/audit.js`:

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

Check discovery inside a session:

Adapted (not in the official docs): the fence language is changed from bash to text because these lines are typed into the interactive Gemini CLI session, not a shell.

```text
/skills list
```

```text
/skills reload
```

Link a skill developed elsewhere:

```bash
gemini skills link .
```

## Notes

- Workspace skills (`.gemini/skills/` or `.agents/skills/`) load only when the folder is trusted (`/trust`); user skills (`~/.gemini/skills/`) are unaffected.
- `SKILL.md` must be exactly named, begin with `---` frontmatter containing `name` and `description`, and sit at the skills root or one directory deep.
- Activation uses the `activate_skill` tool and asks for consent. The `description` decides when the model activates the skill.
- Precedence (low to high): built-in, extension, user, workspace.
- These are Gemini CLI Agent Skills (same SKILL.md convention as the Agent Skills standard), distinct from Claude Code and Codex skill loading rules and install paths.
- Adapted from the official docs: the fence language of the in-session slash command / `@` prompt examples on this page is changed from `bash` to `text` because they are typed into the interactive Gemini CLI session, not a shell.
- Source: https://geminicli.com/docs/cli/tutorials/skills-getting-started (v0.72.1)
- Source: https://geminicli.com/docs/cli/creating-skills (v0.72.1)

## Related

- [Skills getting started](../references/tutorials/skills-getting-started.md)
- [Creating Agent Skills](../references/extensions-skills-hooks/creating-agent-skills.md)
