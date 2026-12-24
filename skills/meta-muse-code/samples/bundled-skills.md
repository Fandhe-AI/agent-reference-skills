---
source: https://dev.meta.ai/docs/cookbook/bundled-skills
---

# Bundled skills

Drive the built-in `/plan`, `/grilling`, `/grill-with-docs` and `/taste` skills on a sample project.

## Signature / Usage

List the skills; each bundled one shows up as `built-in`:

```bash
muse skills list
```

Create the sample project:

```bash
mkdir -p /tmp/skills_demo && cd /tmp/skills_demo && git init -q
cat > README.md <<'EOF'
# Snorkel Ledger

A tiny in-memory ledger for **Glimber** tokens. A Glimber is a unit of reservation
credit. The ledger tracks balances per account and lets you transfer Glimbers between
accounts.

Not yet built: a `transfer` operation with overdraft protection.
EOF
cat > ledger.py <<'EOF'
"""Snorkel Ledger: an in-memory ledger for Glimber tokens."""

class SnorkelLedger:
    def __init__(self):
        self._balances: dict[str, int] = {}

    def open_account(self, name: str, opening_glimbers: int = 0) -> None:
        if name in self._balances:
            raise ValueError(f"account {name!r} already exists")
        self._balances[name] = opening_glimbers

    def balance(self, name: str) -> int:
        return self._balances[name]

    def deposit(self, name: str, glimbers: int) -> None:
        self._balances[name] += glimbers
EOF
git add -A && git commit -q -m "seed snorkel ledger"
```

Launch in the sample project:

```bash
cd /tmp/skills_demo && muse --yolo
```

Plan without implementing (saves a plan to `.agents/plans/` and stops for approval):

```text
/plan Add a transfer(src, dst, glimbers) operation to SnorkelLedger with overdraft
protection. Plan it, do not implement yet.
```

Be interviewed one decision-forcing question at a time:

```text
/grilling I want to add a transfer operation with overdraft protection to
SnorkelLedger. Grill me on the design before I build it.
```

Same interview, with settled decisions written into project docs. Create the file for them first:

```bash
cd /tmp/skills_demo && mkdir -p docs
cat > docs/DECISIONS.md <<'EOF'
# Design Decisions

Durable decisions for the Snorkel Ledger. Each entry is a settled choice with rationale.
EOF
git add -A && git commit -q -m "add docs skeleton"
```

```text
/grill-with-docs Pressure-test the transfer + overdraft design for SnorkelLedger, and
record the settled decisions in docs/DECISIONS.md as we go.
```

Build UI without the AI-made defaults, in a fresh project:

```bash
mkdir -p /tmp/taste_demo && cd /tmp/taste_demo && git init -q
cat > README.md <<'EOF'
# Pemblewick Coffee — landing page

A single-page marketing site for Pemblewick, a small-batch coffee roaster.
One index.html (Tailwind via CDN is fine). Hero, three features, a sign-up CTA.
EOF
git add -A && git commit -q -m "seed taste demo"
cd /tmp/taste_demo && muse --yolo
```

```text
/taste Build index.html for the Pemblewick Coffee landing page from the README. Apply
good design taste.
```

## Options / Props

| Skill | Invoke with | What it does | Stops to ask you? |
| --- | --- | --- | --- |
| `plan` | `/plan` | Grounds a plan in your files, names the key decisions, and stops for approval. | Yes, at the end |
| `grilling` | `/grilling` | Interviews you one decision-forcing question at a time until the design is sharp. | Yes, every question |
| `grill-with-docs` | `/grill-with-docs` | Same interview, plus it writes settled decisions into your project docs. | Yes, every question |
| `taste` | `/taste` | A flat checklist of visual defaults to avoid, so generated UI stops looking AI-made. | No |

## Notes

- All four are explicit-invocation only and load their full `SKILL.md` through `read_skill` for the invoked turn; the TUI shows `Loaded skill <name> · built-in`. This recipe names `/grilling` and `/grill-with-docs`, while the existing skills sample lists `/grill`; names are given as each page states them.
- `/grill-with-docs` needs a named destination for decisions (for example `docs/DECISIONS.md`); `/taste` defers to an explicit brand or style in the prompt or `AGENTS.md`.
- `--yolo` disables approval and the sandbox and trusts the workspace for the run; run it only inside an already-isolated container or VM that holds no real credentials, never on a workstation; limiting the run to a demo folder does not keep the agent away from other files or credentials on the host (see [Run without guardrails](../references/configuration/run-without-guardrails.md)). These are Muse Code's built-in skills, separate from Claude Code skills (anthropic-claude-code-extend), Codex skills (openai-codex) and OpenCode skills (opencode-usage).
- Source: https://dev.meta.ai/docs/cookbook/bundled-skills (retrieved 2026-12-24)

## Related

- [Skills](../references/extending/skills.md)
- [Manage skills](./skills-management.md)
- [Run without guardrails](../references/configuration/run-without-guardrails.md)
