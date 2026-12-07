---
source: https://docs.grok.com/build/agents-window/guides/data-science
---

# Data science

Notebook support, database integration (MCP servers and extensions), data visualization, and reproducible environments (dev containers, Remote-SSH).

## Signature / Usage

Connect a Postgres database through an MCP config:

```json
{
  "mcpServers": {
    "postgres": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-postgres",
        "postgresql://localhost/mydb"
      ]
    }
  }
}
```

Dev container definition (`.devcontainer/devcontainer.json`):

```json
{
  "name": "ds-env",
  "build": { "dockerfile": "Dockerfile" },
  "features": {
    "ghcr.io/devcontainers/features/python:1": { "version": "3.11" }
  },
  "postCreateCommand": "pip install -r requirements.txt"
}
```

```text
# .devcontainer/Dockerfile
FROM mcr.microsoft.com/devcontainers/python:3.11
COPY requirements.txt .
RUN pip install --upgrade pip && \
    pip install -r requirements.txt
```

```text
# requirements.txt
pandas==2.3.0
numpy
# add other dependencies you need for your project
```

## Notes

- For full notebook support, install the Jupyter extension (id: ms-toolsai.jupyter, published by ms-toolsai). Grok Build supports `.ipynb` and `.py` files with inline cell execution; Tab and Agent understand pandas, NumPy, scikit-learn, and SQL magic commands.
- Databases: MCP servers let the agent query a database directly; extensions (PostgreSQL, BigQuery, SQLite, Snowflake) run queries from the editor.
- Visualization: the agent can generate code for Matplotlib, Plotly, and Seaborn.
- FAQ answers in the source: existing Jupyter notebooks open with full cell execution; use Dask or Spark via Remote-SSH for large datasets; R (`.R`) and SQL (`.sql`) files get AI assistance; commit the `.devcontainer` folder to share environments; use the integrated debugger for pipelines.
- Dev containers: Grok Build detects the devcontainer and prompts to reopen in a container, or use the Command Palette (`Cmd+Shift+P` / `Ctrl+Shift+P`) and search `Reopen in Container`.
- Remote development: provision a remote machine, clone the repo with `.devcontainer`, then `Cmd+Shift+P` / `Ctrl+Shift+P` and "Remote-SSH: Connect to Host".
- Distinct from Claude Code, OpenAI Codex, and OpenCode MCP configuration; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/guides/data-science (retrieved 2026-12-07)

## Related

- [Python](./python.md)
- [Web development](./web-development.md)
