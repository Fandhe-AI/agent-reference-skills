# Usage

Ergogen can be run through a web app or the CLI. Both accept a config and produce output artifacts (outlines, PCBs, cases).

## Signature / Usage

### Web App

Use a web-based deployment: `https://ergogen.xyz` (main release) or `https://ergogen.ceoloide.com/` (experimental / dev release, early access to in-progress features). No installation required.

### CLI (global install)

Ergogen needs Node.js 24 or newer.

```shell
npm i -g ergogen
ergogen input.yaml -o output_folder
```

With npm 12 or newer, add `--allow-git=all` to the install command, since two of Ergogen's dependencies come from GitHub.

The input can be a config in YAML / JSON / JavaScript (recognized by content, not extension), a Keyboard Layout Editor (KLE) JSON export, a `.zip` or `.ekb` bundle, or a folder laid out like a bundle (see `references/formats/file-formats.md`).

### CLI (development build)

```shell
git clone https://github.com/ergogen/ergogen.git
cd ergogen
npm install
node src/cli.js input.yaml -o output_folder
```

With npm 12 or newer, `npm install` needs `--allow-git=all` too. The clone starts on `develop` (default branch). Run tests with `npm test`; `npm run coverage` adds a coverage report (HTML in `coverage/`).

## Options / Props

| Flag / Argument | Description |
|-----------------|-------------|
| `input` | Config file, KLE export, bundle (`.zip` / `.ekb`) or bundle-like folder |
| `-o`, `--output` | Output folder (default: `output` in the current folder) |
| `-d`, `--debug` | Also write intermediate files (preprocessed config, points drawing) and include "private" items whose names start with `_` |
| `--clean` | Empty the output folder before writing (the folder itself is kept). Cleans only after the config has gone through, so a failed run leaves old output alone |
| `--svg`, `--generate-svg` | Add an SVG next to each outline DXF (debug mode does this anyway) |
| `--help` | List the options |
| `--version` | Print the version number |

### Exit codes

| Code | Meaning |
|------|---------|
| `0` | The run went through |
| `1` | No config was given |
| `2` | The config is missing or cannot be opened (a broken bundle lands here too) |
| `3` | Something went wrong while processing the config, including text Ergogen cannot parse (the error is printed first) |

## Notes

- To know which files land in the output folder per mode, see `references/formats/file-formats.md` (Output).
- Contributing (README): keep commits a straight chain, rebase on the current `develop`, keep test coverage at 100%.
- The development build gives access to unreleased features not yet on npm.
- Source: https://docs.ergogen.xyz/usage (ergogen-docs commit `00c7367`, fetched 2026-12-10)
- Source: https://github.com/ergogen/ergogen/blob/v4.3.0/src/cli.js (tag `v4.3.0`, commit `a154acd`; option names, aliases and `--version` / `--help` confirmed in the yargs definition)

## Related

- [Getting Started](./getting-started.md)
- [Next Steps](./next-steps.md)
