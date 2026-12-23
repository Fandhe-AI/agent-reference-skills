# Python CLI

The `mcp` command comes with the `mcp[cli]` extra. Every command that takes a file also accepts `file.py:object`; without the suffix it looks for `mcp`, `server` or `app`. It must be an `MCPServer`.

## Inspect a server

```bash
uv run mcp dev server.py
uv run mcp dev server.py --with pandas --with numpy
uv run mcp dev server.py --with-editable .
```

| Flag | Meaning |
| --- | --- |
| `--with-editable, -e <dir>` | Install the project in this directory in editable mode |
| `--with <package>` | Add a package. Repeatable |

## Run a server

```bash
uv run mcp run server.py
uv run mcp run server.py:bookshop
```

```bash
uv run mcp run server.py --transport streamable-http
```

| Flag | Meaning |
| --- | --- |
| `--transport, -t <name>` | `stdio`, `sse` (superseded) or `streamable-http` |

## Register a server with Claude Desktop

> **Warning**: `mcp install` changes `claude_desktop_config.json` and has no dry run. An entry with the same name is replaced. Values from `-v` and `-f` are stored there in plain text.

Adapted (not in the official docs): back up the config first (macOS path).

```bash
cp -i "$HOME/Library/Application Support/Claude/claude_desktop_config.json" "$HOME/claude_desktop_config.backup.json"
```

```bash
uv run mcp install server.py --name "Bookshop"
uv run mcp install server.py -v API_KEY=abc123 -f .env
```

| Flag | Meaning |
| --- | --- |
| `--name, -n <name>` | Entry name. Defaults to the server's name |
| `--with-editable, -e <dir>` | Install the project in this directory in editable mode |
| `--with <package>` | Add a package. Repeatable |
| `--env-var, -v KEY=VALUE` | Set an environment variable. Repeatable |
| `--env-file, -f <file>` | Load environment variables from a `.env` file |

## Print the installed version

Adapted (not in the official docs): the docs name `mcp version` without the `uv run` prefix.

```bash
uv run mcp version
```

## Notes

- `dev`, `run` and `install` import the file, so keep your own `run()` call under `if __name__ == "__main__":`.
- `mcp run` has no host or port flag.
- When an entry is replaced, its existing environment variables are kept unless you set them again.
- `mcp install` fails if the Claude Desktop config directory does not exist. On Windows it is `%APPDATA%\Claude`; on Linux, `$XDG_CONFIG_HOME/Claude` or `~/.config/Claude`.
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/run/index.md (pinned to v2.4.1, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/src/mcp/cli/cli.py and `claude.py` beside it (pinned to v2.4.1, retrieved 2026-12-23)
