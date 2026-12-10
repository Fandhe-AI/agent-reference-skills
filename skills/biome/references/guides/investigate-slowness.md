# Troubleshooting (Investigate Slowness)

Source: https://biomejs.dev/guides/troubleshooting

Investigation steps for when Biome is slow, uses a lot of memory, or does not behave as expected. The cause is often a folder that should not be scanned, or a rule that needs more work than others. The official page was renamed and expanded in 2.6 from `/guides/investigate-slowness` to `/guides/troubleshooting` (the file name keeps the old name).

## Signature / Usage

### Biome is slow

The cause is often that Biome processes more files than necessary, or a rule analyzes the whole project. Try the steps in order and check for improvement after each.

1. Exclude build output. `dist/` / `build/` often contain large minified files. Use force-ignore (`!!`) in `files.includes`. Unlike `!`, `!!` also stops background indexing of these files:

```json
{
  "files": {
    "includes": ["**", "!!**/dist", "!!**/build"]
  }
}
```

2. Check whether project rules are enabled. Detecting import cycles, unresolved imports, floating Promises, and the like requires information about the whole project; when enabled, Biome first scans the project and its dependencies, which can make large codebases several times slower. These are rules of the `project` / `types` domains (`linter/domains.md`). Disable them to see whether they are the cause:

```json
{
  "linter": {
    "domains": {
      "project": "none",
      "types": "none"
    }
  }
}
```

If it improves but you want to keep the rules, dependency scanning is likely the cause. As an experiment, add `"!!**/node_modules"` to `files.includes` to force-ignore `node_modules`. Type information from dependencies then becomes unavailable, so ignore only the dependencies causing the problem.

3. Profile type inference (Biome v2.6 and later). If the slowness comes from the `types` domain, pass `--profile-type-inference` to `lint` / `check`. Results are grouped per file and show only each file's most expensive operations; add `--verbose` to see all operations. The output is long, so profile one file at a time:

```bash
biome lint --profile-type-inference
biome lint --profile-type-inference --verbose src/slow-file.ts
```

4. Find slow files. Record a trace:

```bash
biome lint --log-level=tracing --log-kind=json --log-file=tracing.json
```

`tracing.json` gets large, so filter it with `jq`. Example of per-file analysis time:

```bash
jq 'select(.span.name == "pull_diagnostics") | { path: .span.path, time_busy: .["time.busy"] }' tracing.json > slowest.json
```

Replace `pull_diagnostics` with another span to investigate it:

| Span | What it measures |
| --- | --- |
| `pull_diagnostics` | Linting and analysis of a file |
| `format_file` | Formatting of a file |
| `open_file_internal` | Opening and parsing a file. The `reason` field gives why it was opened |
| `update_module_graph_internal` | Indexing files for project rules (module graph construction) |

Once you know which files are slow, exclude them or report the problem.

To measure per rule, use `--profile-rules` of `biome check` / `biome lint` (setup time such as building the semantic model is not included):

```bash
biome lint --profile-rules
```

### High memory usage

If the editor's Biome process uses a lot of memory, rules of the `project` / `types` domains are likely enabled. To understand types, Biome reads the type definitions (`.d.ts`) of dependencies, including their dependencies. The remedy is the same as in "Biome is slow".

### Check what Biome sees

If something is not as expected, such as files or rules being ignored, `rage` prints Biome's actual configuration and environment:

```bash
biome rage --linter --formatter
```

To follow the processing step by step, write logs to a file with the environment variables `BIOME_LOG_FILE` / `BIOME_LOG_LEVEL`:

```bash
BIOME_LOG_FILE=biome-debug.log BIOME_LOG_LEVEL=debug biome check .
```

### Debugging the editor

If it happens only in the editor, look at the logs of the Biome process the editor uses. The logs of the daemon the editor extension connects to are stored in the `biome-logs` folder:

- Linux: `~/.cache/biome`
- Windows: `C:\Users\<UserName>\AppData\Local\biomejs\biome\cache`
- macOS: `/Users/<UserName>/Library/Caches/dev.biomejs.biome`

On other OSes it is under the system temporary directory. The exact path is given by `biome explain daemon-logs`. Log files rotate every hour. To include logs in a bug report, add `--daemon-logs` to `rage`.

When reporting a VS Code extension problem you may be asked for the LSP trace. Set `biome.lsp.trace.server` to `verbose` and reproduce the action; it appears in the Output panel under `Biome LSP trace (xxx)`.

### Reporting a problem

If it is not resolved, open an issue on Biome's GitHub and include: the output of `biome rage --linter --formatter`, a link to a reproducible repository (if shareable), and for performance problems the number of files in the project and the measured time.

## Notes

- The 2.6 official page restructured the old version's "initial checks" into steps 1-3 above. `!!` patterns are preceded by `**` (`["**", "!!**/dist", "!!**/build"]`). The old example was `["!!dist", "!!build", "!!node_modules"]` (the rule of putting `**` before negated globs is in `configure-biome.md`)
- `--profile-type-inference` was confirmed with `biome lint --help` of 2.6.10. `biome explain daemon-logs` and `biome rage --daemon-logs` were also confirmed with the 2.6.10 CLI
- Source: https://biomejs.dev/guides/troubleshooting/ (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10)

## Related

- [Configure Biome](./configure-biome.md)
