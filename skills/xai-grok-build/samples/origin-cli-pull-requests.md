---
source: https://docs.grok.com/build/agents-window/origin/cli/reference/pull-requests
---

# Origin CLI pull requests

Open, inspect, review, and merge pull requests in Origin from the `origin pr` commands.

## Signature / Usage

Target a pull request by number, branch, or the current branch:

```bash
origin pr view 13        # pull request 13
origin pr view my-branch # pull request for my-branch
origin pr view           # pull request for the current branch
```

Common subcommands:

```bash
origin pr create -t "Fix CI"
origin pr checks
origin pr review --approve
origin pr comment -b "LGTM"
origin pr merge
```

Search across repositories with qualifiers:

```bash
origin pr search 'org:acme author:@me is:open'
origin pr list --search 'org:acme author:@me is:merged merged:>=2026-08-01' -L 200 --json number,title,repo,url
```

## Options / Props

| Option | Description |
| --- | --- |
| `-t, --title <title>` | Title of the pull request (`create`) |
| `-d, --draft` | Create as a draft |
| `--stack-on <target>` | Stack the new pull request on an existing one, by number or branch |
| `-R, --repo <org/name>` | Override the repository inferred from `ORIGIN_REPO` or the `origin` git remote |
| `--json <fields>` | Output JSON with the fields you list |

## Notes

- Origin is in early beta. Run `origin pr refresh` only if `origin pr view` or `origin pr checks` still report the previous head commit; pushing normally snapshots a new version.
- `origin pr review` files a formal review (withdraw one with `origin pr review dismiss <review-id> -m "..."`); `origin pr comment` adds a discussion comment, or an inline one with `--path` and `--line`.
- Search needs qualifiers (free-text words are not searchable yet) and reads one namespace at a time, so name it with `org:` or `repo:`; raise `-L` when you need every match.
- Origin's `origin` CLI is distinct from the GitHub `gh` CLI.
- Source: https://docs.grok.com/build/agents-window/origin/cli/reference/pull-requests (retrieved 2026-12-24)

## Related

- [cli-pull-requests reference](../references/origin/cli-pull-requests.md)
- [cli-commands reference](../references/origin/cli-commands.md)
- [cli-stacks reference](../references/origin/cli-stacks.md)
