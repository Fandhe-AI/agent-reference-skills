# Brief: Azure hand-written guide pipeline — page inventory, fetch, issue units (2026-12-02)

Read first: `brief-phase0-common.md` (paths, hard rules — all apply), `decisions.md` (ALL user decisions — binding),
`phase0-summary.md`, `phase0-A.md` (fetch method, defects, `clean_page.py`, `split_sections.py`), `phase0-B.md` (license tiers,
`doc_sources.tsv`), `$R/_/local-plans/azure-skills.md`, `$R/AGENTS.md`, `$R/.claude/rules/reference-template.md`,
`$R/.claude/rules/skill-update-pitfalls.md`. Another agent builds the machine generators in parallel (`brief-gen.md`; it owns
`tools/gen_*`, `out/gen*`, `out/units*`, `layout.md`) — read `layout.md` when it appears and follow it; do not edit its files. You own
`tools/guide_*`, `data/guides/`, `out/guides*`.

Goal: everything needed so that hand-written guide pages can be written later by agents working in separate git worktrees, each issue
= one PR, reading inputs by ABSOLUTE path from `$Z` (worktrees do not contain the gitignored `_/`).

## Tasks
1. **Page inventory** per skill (41 skills, decision: all transcribable guide pages): from each service's `toc.json` (`data/toc/`) list
   the en-us pages of tier 1 / tier 3 services (tier 2 = none; retiring = none; exclude Go code; exclude ARM template reference
   `/azure/templates`), with URL, toc path, mirror repo + path + `git_commit_id` (tier 1), and proposed reference category
   (`references/<category>/`, ≤ 22 categories per skill like GCP). Write `data/guides/<skill>.tsv`. Report counts per skill vs the estimate.
2. **Fetch + clean** (`tools/guide_fetch.py`): Learn Markdown (`Accept: text/markdown`, en-us, `?view=` pinned where versions mix),
   plus HTML only for pages with tables / heading mismatches to restore `<br>` cell breaks and the H1 (decision in `decisions.md`);
   `clean_page.py`; record `git_commit_id` and retrieval date per page; 4 parallel max, back off on 429. Fetch ALL inventoried pages
   into `$Z/data/guides/pages/<skill>/…` (durable — these are the inputs the issue agents will read), with an index TSV and a list of
   un-restorable spots for manual review. Long pages get a `split_sections.py` section index.
3. **Unit lists for the issue tree**: group pages into PR-sized units (≤ 4,350 lines / 328,000 bytes of OUTPUT; estimate output size
   from the cleaned input size with the GCP ratio you measure from 3 GCP hand pages vs their twins), keeping a category together where
   possible, ordered per skill. Write `out/guides-units-v1/<skill>-<n>.tsv` (URL, input path, target page path) and a summary table.
   Each unit must be self-contained: target paths, category README entries it adds, and the partial-SKILL.md rule (later parts extend the
   description cumulatively).
4. **Issue body template** (`out/guides-units-v1/ISSUE_TEMPLATE.md`, English instructions + Japanese title line): what the implementing
   agent must do for one unit — read inputs by absolute path, write pages per the template (verbatim code, `Adapted (not in the official
   docs): …` before a changed fence, Notes `- Source:` with URL + git_commit_id + retrieval date, English bodies), update category README
   and the partial SKILL.md, run the checks (absolute paths to `$Z/tools/check_skills.py` etc. and markdownlint), and the standing rules
   (no deletes, no Azure login/APIs, English sources only, no fabrication, pre-check the Codex-repeated patterns from
   skill-update-pitfalls.md). Validate the template by doing ONE pilot unit yourself into `$S/pilot/skills/…` (not the repo) and running
   the checks on it; report the result.

Report (Japanese, short): page counts per skill, fetch results (pages, failures, manual-review spots), unit totals, pilot result,
files created, open questions.
