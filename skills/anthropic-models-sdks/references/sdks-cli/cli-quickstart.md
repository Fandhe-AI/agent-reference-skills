<!-- source: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart / last verified: 2026-12-23 -->

# CLI quickstart

Install the `ant` command-line tool, authenticate, and send your first request to the Claude API.

## Signature / Usage

The `ant` CLI provides access to the Claude API from your terminal. Every API resource is exposed as a subcommand, with output formatting, response filtering, and YAML or JSON file input.

Installation:

```bash
brew install anthropics/tap/ant
```

```bash
go install github.com/anthropics/anthropic-cli/v2/cmd/ant@latest
```

```bash
export PATH="$PATH:$(go env GOPATH)/bin"
```

```bash
ant --version
```

The official curl installation (macOS, Linux, WSL) pipes the install script into a shell. Download it, inspect it, then run it, pinning the version:

Adapted (not in the official docs): download, inspect, then run instead of piping into `sh`.

```bash
curl -fsSL -o ant-install.sh https://platform.claude.com/install/ant.sh
less ant-install.sh
sh ant-install.sh 2.24.0
```

Authenticate and send a request:

```bash
ant auth login

ant messages create \
  --model claude-opus-5-6 \
  --max-tokens 1024 \
  --message '{role: user, content: "Hello, Claude"}'
```

Shell completion is available for bash, zsh, fish, and PowerShell via `ant @completion <shell>`.

## Notes

- `go install` requires Go 1.26.11 or later and puts the binary in `$(go env GOPATH)/bin`.
- On Windows, install the CLI inside WSL; if you sign in there, run your code there too so that it finds the sign-in.
- To update a curl installation, run the install command again. A version from the GitHub releases page can be given to the script as an argument.
- The curl installation commands above are adapted from the official `curl ... | sh` one-liners so the script can be inspected before it runs.
- Source: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart (retrieved 2026-12-23).
- Compared to `curl`, `ant` builds request bodies from typed flags or piped YAML instead of hand-written JSON, inlines file contents into string fields with an `@path` reference, extracts response fields with `--transform` (no separate `jq` needed), and auto-paginates list endpoints.
- This is the CLI for the Claude API (platform.claude.com). It is a different product from the Claude Code CLI (see anthropic-claude-code).

## Related

- [CLI authentication options](./cli-authentication.md)
- [Using the CLI](./cli-using.md)
- [CLI scripting and automation](./cli-scripting.md)
