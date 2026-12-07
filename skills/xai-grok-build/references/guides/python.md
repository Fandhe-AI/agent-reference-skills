---
source: https://docs.grok.com/build/agents-window/guides/python
---

# Python

Setting up Grok Build for Python: prerequisites, extensions, uv and Ruff, interpreter selection, Black formatting, PyLint, MyPy, and debugging.

## Signature / Usage

Install the tools:

```bash
pip install uv
```

```bash
pip install ruff
```

```bash
pip install black
```

Format on save with Black in `settings.json`:

```json
{
  "python.formatting.provider": "black",
  "editor.formatOnSave": true,
  "python.formatting.blackArgs": ["--line-length", "88"]
}
```

Linting with PyLint:

```bash
pip install pylint
```

```json
{
  "python.linting.enabled": true,
  "python.linting.pylintEnabled": true,
  "python.linting.lintOnSave": true
}
```

Type checking with MyPy:

```bash
pip install mypy
```

```json
{
  "python.linting.mypyEnabled": true
}
```

## Notes

- Prerequisites: Python (3.8 or higher recommended), Git, and Grok Build installed and updated.
- Essential extensions: Python (Microsoft), Cursor Pyright, Python Debugger, Ruff. Links use `cursor:extension/...` URIs in the source.
- Select the interpreter via the Command Palette: "Python: Select Interpreter".
- Debugging: set breakpoints in the gutter, use the Debug panel (Cmd/Ctrl + Shift + D), configure `launch.json`.
- Framework support listed: Django, Flask, FastAPI; Jupyter, NumPy, Pandas; TensorFlow, PyTorch, scikit-learn; pytest, unittest; requests, aiohttp; SQLAlchemy, psycopg2.
- This guide credits Jack Fields' article on a VS Code Python setup.
- Distinct from Claude Code, OpenAI Codex, and OpenCode; this page describes Grok Build only. The `python.formatting.*` and `python.linting.*` settings are reproduced as the source gives them.
- Source: https://docs.grok.com/build/agents-window/guides/python (retrieved 2026-12-07)

## Related

- [Data science](./data-science.md)
- [JavaScript & TypeScript](./javascript-typescript.md)
