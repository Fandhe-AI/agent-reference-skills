# skills

| Name | Description | Path |
| --- | --- | --- |
| architect | Sketch types, signatures, and module structure before code, then stay in the loop while implementation fills in. | [architect.md](./architect.md) |
| arena | Spawn N parallel candidates at the same task, pick a base, graft the strongest parts of the losers into it. | [arena.md](./arena.md) |
| automate-me | Use for "automate me", "create/update/refresh my -mode skill", "turn/capture my preferences or working style into a skill", or wanting agents to follow how the user works. | [automate-me.md](./automate-me.md) |
| benchmark-checklist | Vet a perf measurement (limiter, tuning, limits, errors, repeatability, relevance, and whether the work happened) before you report or act on it. | [benchmark-checklist.md](./benchmark-checklist.md) |
| blast-radius | Find what a change could break somewhere else before it ships, beyond the diff, and prove the one fact it's safe because of by running real code instead of writing it up. | [blast-radius.md](./blast-radius.md) |
| bro | Restate the last message in plain human language, with no jargon. | [bro.md](./bro.md) |
| correct | Find the mistakes agents keep repeating in this repo and make each one impossible. | [correct.md](./correct.md) |
| create-formal-verification-skill | Generate a project-local skill that formally verifies the code where a bug costs the most and tests reach the least, in any language, with whichever verification tool fits. | [create-formal-verification-skill.md](./create-formal-verification-skill.md) |
| create-verification-skill-feature-map-create-note | Feature-map example "Create a note": Create note lets a user save a titled note from the browser or CLI, cancel an unfinished draft, and confirm the saved note from a second user-facing view. | [create-verification-skill-feature-map-create-note.md](./create-verification-skill-feature-map-create-note.md) |
| create-verification-skill-feature-map-example | Feature-map example "Notes verification map": This directory is the maintained source for verifying the user-facing behavior of Notes. | [create-verification-skill-feature-map-example.md](./create-verification-skill-feature-map-example.md) |
| create-verification-skill-feature-map-search | Feature-map example "Search notes": Search lets a user find notes by title or body text, inspect a matching note, and distinguish no matches from an unavailable search. | [create-verification-skill-feature-map-search.md](./create-verification-skill-feature-map-search.md) |
| create-verification-skill | Generate a project-local verification skill that drives your app the way a user does — any language, framework, or platform. | [create-verification-skill.md](./create-verification-skill.md) |
| figure-it-out | Design an auditable playbook when no narrower one fits: a large migration, an ambitious multi-part change, or work a human reviews after stepping away. | [figure-it-out.md](./figure-it-out.md) |
| how | Use for "how does X work", code walkthroughs before changing something, and placement / ownership / layering questions ("where should this live", "which package owns this", "is this the right layer"). | [how.md](./how.md) |
| in-your-own-words | Restate in your own words what you think the user's goals are and what problem they're trying to solve. | [in-your-own-words.md](./in-your-own-words.md) |
| interrogate | Use for "interrogate", "adversarial review", "multi-model review", "challenge this", "stress test this code", "find blind spots", or "tear this apart". | [interrogate.md](./interrogate.md) |
| ketchup-video | Catch the user up like /ketchup, with a short subtitled video of slides for what happened and the waiting calls as text under it. | [ketchup-video.md](./ketchup-video.md) |
| ketchup | Catch the user up on what changed in this chat since their last message, in plain words and small visuals. | [ketchup.md](./ketchup.md) |
| maintain-formal-verification-skill | Bring a project's formal verification back in line with the code after the code changes: find the commits that touched verified code, update the model, harness, or properties to describe the code as it is now, rerun, and say whether each failure is drift in the verification or a bug in the code. | [maintain-formal-verification-skill.md](./maintain-formal-verification-skill.md) |
| maintain-verification-skill | Periodic pass that keeps a project's verification skill and feature map honest: parallel source readers per feature, one live session driving every feature, at most one PR of proven corrections. | [maintain-verification-skill.md](./maintain-verification-skill.md) |
| no-comments | Spawn Comment Sicko, fix accepted findings, and offer encodings for claimed constraints. | [no-comments.md](./no-comments.md) |
| no-prose | Audit unstructured agent-facing prose, replace enforceable rules with code, types, lints, and tests, and prune remaining text by blinded ablation. | [no-prose.md](./no-prose.md) |
| poteto-help | Guides users through pstack setup, /poteto-mode, and picking the skill, playbook, or principle for a task. | [poteto-help.md](./poteto-help.md) |
| recall | Reconstruct your recent working context from your own chat history, live state, and the shared record (user reports, prior fixes, incidents), then hand back a tight current-state brief. | [recall.md](./recall.md) |
| reflect | Mine the active transcript for durable learnings and route each to a concrete edit on an existing skill. | [reflect.md](./reflect.md) |
| reframe | Teach the expert words for what the operator is building, borrow words from neighboring fields that solved the same problem, then rewrite their description with them. | [reframe.md](./reframe.md) |
| setup-pstack | Configure which models pstack uses per role and at what reasoning budget. | [setup-pstack.md](./setup-pstack.md) |
| sharpen | Make a task deeper, not bigger, then rewrite the prompt. | [sharpen.md](./sharpen.md) |
| show-me-your-work | Keep a reviewable decision trail for long-running or unattended work: a TSV log with one row per decision (what, why, evidence, result). | [show-me-your-work.md](./show-me-your-work.md) |
| statechart | Check a TLA+ model with TLC or a Lean 4 proof and draw it as Mermaid. | [statechart.md](./statechart.md) |
| swarm | Fan out N parallel workers, drain them, and return one report. | [swarm.md](./swarm.md) |
| tdd | Use only when the user explicitly asks for TDD, a failing test, or a regression test, OR when the bug has an obvious cheap local test target. | [tdd.md](./tdd.md) |
| teach | Explain a body of work plainly so a person actually understands it. | [teach.md](./teach.md) |
| technical-writing | Layered technical-writing standard: Diátaxis structure, Google developer style sentences, STE instruction rules, Global English syntax. | [technical-writing.md](./technical-writing.md) |
| typescript-best-practices | TypeScript best practices. | [typescript-best-practices.md](./typescript-best-practices.md) |
| unslop | Cut AI tells from any writing. | [unslop.md](./unslop.md) |
| why | Use for 'why does X work this way', 'why we picked Y', design rationale, regressions, postmortems, or data-backed thresholds. | [why.md](./why.md) |
