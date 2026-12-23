---
source: https://docs.grok.com/build/agents-window/api/origin/mcp/tools
---

# Origin MCP tool reference

Every tool the Origin MCP server at `https://api.origin.cursor.com/mcp` lists, in listing order. Parameters are the JSON Schema clients receive from `tools/list`.

## Signature / Usage

Destructive tools carry this flag in `tools/list`:

```text
_meta["cursor/requiresConfirmation"]: true
```

Example tool entry (`get_repository`): read-only, no confirmation, available on the read-only endpoint, requires scope `repository:metadata:read`. Parameters `owner` (string, required: Origin namespace slug from list_namespaces or an earlier result; a GitHub owner or org name is not an Origin namespace unless list_namespaces returns it) and `name` (string, required). Returns `id`, `owner`, `name`, `fullName`, `defaultBranch`, `cloneUrl`, `mirror`, `visibility`, `allowMergeCommit`, `allowSquashMerge`, `deleteBranchOnMerge`.

## Options / Props

| Tool | Access | Summary |
| --- | --- | --- |
| `get_repository` | Read-only | Get one Origin repository by owner and name, including default branch, mirror state, visibility, and merge settings. |
| `list_repositories` | Read-only | List Origin repositories belonging to an owner slug. |
| `list_namespaces` | Read-only | List the Origin namespaces (owner slugs) the caller can list repositories in, ordered by slug. |
| `list_group_members` | Read-only | List the direct user members of one Origin review or ownership group visible to the caller for a repository. |
| `create_repository` | Writes | Create an empty Origin-hosted repository. |
| `get_file_contents` | Read-only | Read one path at a ref in an Origin-hosted repository. |
| `get_git_tree` | Read-only | List a git tree in an Origin-hosted repository at a tree SHA, commit SHA, branch, tag, or HEAD. |
| `get_blame` | Read-only | Read git blame for one file at a ref in an Origin-hosted repository. |
| `get_tree_blame` | Read-only | Read the last-touching commit for each immediate child of a directory at a ref. |
| `get_codeowners` | Read-only | Resolve CODEOWNERS owners for 1 to 100 repository paths at a ref. |
| `grep_contents` | Read-only | Search file contents across one Origin-hosted repository at a ref, which defaults to the default branch. |
| `list_branches` | Read-only | List branch names and tip commit SHAs for an Origin-hosted repository. |
| `list_commits` | Read-only | List commits from a branch or starting ref, optionally filtered by author or committer emails, by inclusive since and until bounds on committer time, and by a repository path as `git log --full-history -- <path>` does. |
| `commit_read` | Read-only | Read one commit in an Origin-hosted repository. |
| `list_commit_pull_requests` | Read-only | List pull requests associated with a commit SHA, returning only the first non-empty tier: open or draft with head at the commit, then any (incl. merged/closed) with head at the commit, then those whose merge commit is the commit. |
| `compare_commits` | Read-only | Compare two refs of an Origin-hosted repository relative to their merge base. |
| `sync_mirror` | Destructive, reaches outside Origin | Sync a mirrored repository from upstream, waiting for a ref or optional SHA. |
| `list_pull_requests` | Read-only | List pull requests filtered by state, head, author, authorPerformedVia, base, stackId, mergeCommitShas, or mergedSince/mergedUntil, sorted by creation or update time. |
| `search_pull_requests` | Read-only | Search pull requests across the Origin-hosted repositories the caller can read, in GitHub's pull request search syntax. |
| `pull_request_read` | Read-only | Read one pull request through a single view: summary, files, commits, reviews, comments, threads, or timeline. |
| `get_pull_request_requirements` | Read-only | Read what an open pull request needs before it can merge, as Origin evaluates it at headSha. |
| `get_pull_request_attachment` | Read-only | Fetch one image, recording, or file attached to a pull request. |
| `upload_pull_request_attachment` | Writes | Upload one image or video and return a cursor.com user-attachments URL that only readers of the repository can open. |
| `create_pull_request` | Writes | Create a pull request from an already-pushed branch. |
| `update_pull_request` | Writes | Update a pull request's title, description, and lifecycle through the public fields. |
| `update_pull_request_base` | Writes | Retarget a pull request's base branch, stack it on another pull request, or move it off its stack. |
| `merge_pull_request` | Destructive | Merge a pull request, or a stack up to and including it. |
| `create_pull_request_review` | Writes content other people see | Submit a comment, approval, or request-changes review. |
| `update_pull_request_review` | Writes content other people see | Correct the body of an existing review. |
| `dismiss_pull_request_review` | Destructive | Dismiss a submitted approve or request-changes review. |
| `create_pull_request_comment` | Writes content other people see | Create a general discussion comment. |
| `create_pull_request_inline_comment` | Writes content other people see | Create a file-level, single-line, or line-range inline comment, optionally against a specific version. |
| `reply_pull_request_review_thread` | Writes content other people see | Reply to an existing review thread by pull request number and thread ID. |
| `update_pull_request_review_thread` | Writes content other people see | Resolve or reopen a review thread by thread ID. |
| `update_pull_request_comment` | Writes content other people see | Correct an existing pull request comment body. |
| `update_pull_request_labels` | Writes | Replace every label on a pull request with the provided names. |
| `create_label` | Writes | Create a repository label so update_pull_request_labels can apply it. |
| `request_pull_request_reviewers` | Writes content other people see | Request reviewers on a pull request. |
| `remove_pull_request_reviewers` | Writes content other people see | Remove requested reviewers from a pull request. |
| `checks_read` | Read-only | Read checks for one target: a pull request, commit, suite, or run. |
| `rerun_checks` | Writes content other people see | Ask the CI app that reported a check run to run it again. |
| `list_rulesets` | Read-only | List the rulesets on a repository as summaries. |
| `get_ruleset` | Read-only | Read one ruleset by its id from list_rulesets. |
| `get_repository_access` | Read-only | Read who can access an Origin-hosted repository. |

## Notes

- List tools: `pageSize` defaults to 30 and is at most 100; pass the previous `nextPageToken` as `pageToken` (e.g. `list_repositories`, `list_namespaces`, which require `namespace:repositories:read`).
- Per-tool parameter tables, limits, and return fields beyond `get_repository` are in the official page; not reproduced here.
- Tools only see repositories hosted on Origin. These tools belong to Origin's MCP server, not Claude Code or Codex MCP configuration (see mcp-spec for the protocol).
- Source: https://docs.grok.com/build/agents-window/api/origin/mcp/tools (retrieved 2026-12-24)

## Related

- [Origin MCP server](./api-mcp.md)
- [Scopes](./api-scopes.md)
