---
source: https://antigravity.google/docs/jupyter-notebooks
---

# Jupyter notebooks

Inspect Jupyter notebooks (`.ipynb`) directly alongside your conversation, switch between rendered cells and raw JSON, leave inline comments on specific cells, and collaborate with the agent to create, update, and run notebooks.

## Signature / Usage

Ask the agent to run a notebook from the terminal and summarize the outputs or errors, for example with:

```text
jupyter nbconvert --to notebook --execute --inplace <notebook.ipynb>
```

or `papermill`.

## Options / Props

What the notebook viewer renders (standard `nbformat` v4 notebooks and legacy `nbformat` v3 (`worksheets`) notebooks):

| Element | How it renders |
| --- | --- |
| **Markdown cells** | Formatted Markdown, including headings, lists, links, inline code, tables, and images resolved relative to the notebook's directory. |
| **Code cells** | Execution count gutter (`[1]`, `[2]`, or `[ ]` when unexecuted) next to syntax-highlighted code using the notebook's language metadata (defaulting to Python). |
| **Image outputs** | Inline `image/png`, `image/jpeg`, and `image/gif` plots and figures. |
| **Text outputs** | Standard output (`stdout`), standard error (`stderr`), and plain-text execution results (`text/plain`). |
| **Error outputs** | Exception names, messages, and tracebacks highlighted in error styling. |

## Notes

- Available on: Antigravity App, Antigravity CLI, Antigravity IDE.

### Antigravity App

- Open a notebook in the side panel: click a `.ipynb` file link or `@`-mention chip in a conversation; click **+** in the side panel header, choose **Open File**, and search for the file; or open the **Overview** panel and select the file from the file list.
- **Preview** / **Raw** toggle in the side panel header switches between rendered cells and the underlying `.ipynb` JSON text. If a file contains malformed JSON or an invalid notebook structure, Antigravity falls back to **Raw** and disables **Preview** with a tooltip describing the parse error.
- Comment on cells: hover over a cell or select lines in the rendered notebook, click **Add inline comment** (**+**), type feedback, and click **Add Comment**. Comments are anchored to the corresponding lines in the underlying `.ipynb` file and attached to your next message.
- Review diffs: when you inspect changes in the **Review** pane or toggle **Show Diff** on a modified `.ipynb`, Antigravity strips cell outputs before computing conversation turn diffs so diffs stay focused on code and Markdown edits.
- Work with the agent: reference a notebook with `@` followed by the name (for example, `@analysis.ipynb`); ask it to create or update cells or generate a new `.ipynb`; or ask it to execute a notebook from the terminal (for example, with `jupyter nbconvert --to notebook --execute --inplace` or `papermill`).

### Antigravity CLI

- Reference a notebook with `@` followed by the path (for example, `@notebooks/analysis.ipynb`); ask the agent to create or edit notebooks or update cells and metadata; ask it to run notebooks via `jupyter nbconvert --to notebook --execute --inplace <notebook.ipynb>` or `papermill`; run `/diff` to review changes to `.ipynb` files (cell outputs are stripped from turn diffs).

### Antigravity IDE

- Open `.ipynb` files directly in the editor's interactive notebook interface to edit cells, select local or remote Jupyter kernels, and run cells interactively while collaborating with the agent in the side panel: run individual cells or the full notebook and inspect rich outputs inline, and reference the active notebook in the agent side panel to ask for new cells, debugging help, or refactoring.
- Source: https://antigravity.google/docs/jupyter-notebooks (retrieved 2026-12-07)

## Related

- [at-mentions.md](./at-mentions.md)
- [review-changes.md](./review-changes.md)
- [side-panel.md](./side-panel.md)
- Antigravity docs (plain text, other scopes): Features (https://antigravity.google/docs/features)
