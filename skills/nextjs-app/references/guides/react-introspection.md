# React Introspection with agent-browser

Inspect a running Next.js app with [`agent-browser`](https://agent-browser.dev/react) to find the React component behind a piece of UI, list Suspense boundaries, and record which components render after an interaction.

## Signature / Usage

```bash filename="Terminal"
export AGENT_BROWSER_SESSION=react-introspection
agent-browser --enable react-devtools open http://localhost:3000
```

```bash filename="Terminal"
agent-browser react tree --json
```

```bash filename="Terminal"
agent-browser react inspect 42 --json
```

```bash filename="Terminal"
agent-browser react suspense --json
```

```bash filename="Terminal"
agent-browser react renders start
```

```bash filename="Terminal"
agent-browser react renders stop --json
```

## Options / Props

| Command | Description |
| --- | --- |
| `agent-browser --enable react-devtools open <url>` | Opens a route with React inspection enabled; use the same browser session for the following commands |
| `react tree --json` | Component names, IDs, and parent relationships |
| `react inspect <id> --json` | Props, hooks, state, and source location (when available) of one component |
| `react suspense --json` | Suspense boundaries on the page; `--only-dynamic` hides static entries |
| `react renders start` / `react renders stop --json` | Record renders around one interaction and report component names and render counts |

## Notes

- With `--json`, these commands wrap their formatted output in a JSON response; read the report text for values such as component IDs and render counts.
- Replace `42` with a component ID taken from the tree.
- If the agent uses `next-dev-loop`, reuse the browser session the Skill opened.
- The Suspense list helps find candidates. It does not measure a layout shift or prove which boundary caused it; confirm with the Layout shifts track in Chrome Performance.
- `agent-browser` is a separate tool and must be installed first (https://agent-browser.dev/).
- Source: https://nextjs.org/docs/app/guides/ai-agents/react-introspection (v16.5.3)

## Related

- [AI Coding Agents](./ai-agents.md)
- [Streaming](./streaming.md)
