# Addendum to brief-sap-write.md (2026-12-01, wave 2c relaunch)

Lessons from main's mechanical check (`sapchk.py`) of waves 1–2b. Apply them while writing.

1. **Fences inside list items.** When the twin's fence is indented (for example 3 spaces under a numbered step), dedent every code line by exactly the fence's own indent. The fence must then match a contiguous range of the twin's lines. Do not drop lines in the middle of a block. Omit only whole blocks, or end the range early.
2. **Every page has at least one fence.** Prefer a block from the page's own twin range. Otherwise borrow a related block verbatim from another twin in your scope, or from gcloud help593, and add a `- Snippet taken from <URL>` Notes line. If nothing related exists, merge the page into a sibling.
3. **Secrets typed at a prompt.** `read -r VAR` for a password or key becomes `read -rs VAR`. Put an `Adapted (not in the official docs): ...` line before the fence and a Notes line.
4. **`curl ... | bash`** becomes download → inspect → run, with an Adapted line. Or leave the block out and say so in Notes.
5. **Adapted lines** sit outside the fence, on the line just before it. Never put editor comments inside a fence.
6. **Merged BTP / on-premises pages** cover both editions:
   - Put both `- Source:` URLs in Notes.
   - Use `### SAP BTP edition` / `### On-premises or any cloud edition` subsections where the code differs.
   - Put edition-condition sentences in the text, for example "on-premises or any cloud edition v1.15" or "SAP BTP edition v1.1".
7. **Existing files in your category directories** were written by an earlier agent that was stopped mid-run:
   - Read them first. Keep them if they follow the brief, and continue from there.
   - You may Edit them to fix Related links or to finish them.
   - Do not delete anything. If a file should not exist, report it to main.
8. **README.md** is H1 plus the index table only, listing exactly the pages in the directory.
9. **Your report** is the last message. Main cannot read the files you write as a report, so put everything in that message.
