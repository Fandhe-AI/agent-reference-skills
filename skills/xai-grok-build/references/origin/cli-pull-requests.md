---
source: https://docs.grok.com/build/agents-window/origin/cli/reference/pull-requests
---

# Origin CLI pull request commands

Every `origin pr` subcommand with its options. Most subcommands take an optional `[target]`: a number (`13` or `#13`), an Origin pull request URL, or a branch name; omit it to use the open or draft pull request for the current branch.

## Signature / Usage

```bash
origin pr view 13        # pull request 13
origin pr view my-branch # pull request for my-branch
origin pr view           # pull request for the current branch
```

Search and diff examples:

```bash
origin pr search 'org:acme author:@me is:open'
origin pr list --search 'org:acme author:@me is:merged merged:>=2026-08-01' -L 200 --json number,title,repo,url
```

```bash
origin pr diff 123 -- src/ '*.md'
```

Help:

```bash
origin pr --help
origin pr create --help
origin pr thread --help
```

### Subcommands

| Subcommand | Description | Usage |
| --- | --- | --- |
| `create` \| `new` | Open a pull request against an Origin repo | `origin pr create -t "Fix CI"` |
| `list` \| `ls` | List pull requests in a repository | `origin pr list` |
| `search [query..]` | Search pull requests across repositories | `origin pr search is:open author:@me` |
| `status` | Show the pull requests relevant to you in a repository | `origin pr status` |
| `view [target]` | Display a pull request, and optionally its diff, checks, comments, or agents | `origin pr view 13` |
| `diff [target]` | View the diff for a pull request | `origin pr diff` |
| `checks [target]` | Show check status for a pull request | `origin pr checks` |
| `requirements [target]` | Show what a pull request still needs before it can merge | `origin pr requirements` |
| `watch [target]` | Wait until its checks settle, the pull request merges, its head moves, or a comment matches | `origin pr watch` |
| `checkout [target]` | Fetch and check out the pull request branch | `origin pr checkout 13` |
| `edit [target]` | Edit the title, body, base branch, labels, or reviewers | `origin pr edit -t "New title"` |
| `ready [target]` | Mark a draft as ready for review | `origin pr ready` |
| `reviewer` | List, request, and remove requested reviewers, and look up who can review | `origin pr reviewer list` |
| `review [target]` | Add a review | `origin pr review --approve` |
| `comment [target]` | Add a discussion or inline comment, or edit or delete one | `origin pr comment -b "LGTM"` |
| `thread` | List, view, resolve, reopen, and reply to review threads | `origin pr thread list` |
| `merge [target]` | Merge a pull request, or a stack up to and including it | `origin pr merge` |
| `close [target]` | Close a pull request | `origin pr close` |
| `reopen [target]` | Reopen a closed pull request | `origin pr reopen` |
| `refresh [target]` | Snapshot a new version from the current refs | `origin pr refresh` |

## Options / Props

### Create

| Option | Description |
| --- | --- |
| `-t, --title <title>` | Title of the pull request |
| `-b, --body <body>` | Body of the pull request |
| `--description <text>` | Description of the pull request |
| `-F, --body-file <path>` | Read the body from a file. Use `-` for stdin |
| `-H, --head <branch>` | Branch that holds your commits (default: current branch) |
| `-B, --base <branch>` | Branch you want your code merged into (default: the `--stack-on` parent's head branch, else the repo default branch) |
| `--stack-on <target>` | Stack the new pull request on an existing one, by number or branch |
| `-l, --label <name>` | Add a label by name. Repeatable or comma-separated |
| `-r, --reviewer <reviewer>` | Request a review by email, `org/team` slug, full name of a person, team, or bot, or ID (`user_…`, `grp_…`, `sa_…`). Repeatable or comma-separated |
| `--push` | Push the head branch without prompting when it isn't on the remote yet |
| `--remote <remote>` | Remote to push to when the head branch isn't on the remote (default: `origin`) |
| `--status <status>` | Initial status: `draft` or `open` (default: `open`) |
| `-d, --draft` | Create as a draft. Alias for `--status draft` |
| `-f, --fill` | Use commit information for the title and body |
| `--attach <path>` | Attach a local image or video to the description. Repeatable, up to 50 |
| `--fill-first` | Use the first commit's information for the title and body |

### List and status

| Command | Option | Description |
| --- | --- | --- |
| `list` | `-s, --state <state>` | Filter by state: `open`, `closed`, `merged`, `draft`, or `all` (default: `open`) |
| `list` | `--mine` | Only show pull requests you authored |
| `list` | `-B, --base <branch>` | Filter by base branch |
| `list` | `-H, --head <branch>` | Filter by head branch |
| `list` | `--file <path>` | Filter by a changed path. Repeatable; a trailing `/` matches a folder prefix |
| `list` | `-S, --search <query>` | Search with pull request search syntax. Adds `is:open` when neither the query nor `--state` names a state |
| `list` | `-A, --author <user>` | Filter by author |
| `list` | `-a, --assignee <user>` | Filter by assignee |
| `list` | `-l, --label <name>` | Filter by label. Repeatable |
| `list` | `--commit <sha>` | Find the pull requests for one full commit SHA: the branch tip, a pushed version, or a merge commit. Can't be combined with `--search`, `--limit`, or any filter |
| `list` | `-L, --limit <number>` | Maximum number of items to fetch (default: `30`) |
| `list` | `--json <fields>` | Output JSON with the fields you list, for example `number,title,status` |
| `status` | `-c, --conflict-status` | Show the merge conflict status of each pull request |

### Search

| Option | Description |
| --- | --- |
| `-R, --repo <org/name>` | Filter on a repository. Repeatable |
| `--owner <owner>` | Filter on a repository owner. Repeatable |
| `--author <user>` | Filter by author |
| `--assignee <user>` | Filter by assignee |
| `--label <name>` | Filter on a label. Repeatable |
| `-L, --limit <number>` | Maximum number of results to fetch (default: `30`) |
| `--json <fields>` | Output JSON with the fields you list, for example `number,title,repo,url` |

### View, diff, and checks

| Command | Option | Description |
| --- | --- | --- |
| `view` | `--diff` | Show the collected patch diff for the selected version |
| `view` | `--checks` | Include the mergeability and check summary and, for an open or draft pull request, what it still needs from reviewers |
| `view` | `--timeline` | Show the timeline: who closed, reopened, renamed, labeled, or requested review, and when |
| `view` | `-c, --comments` | Show comments and reviews, with per-thread resolution state |
| `view` | `--agents` | Show the cloud agents attached to the pull request |
| `view` | `--name-only` | With `--diff`, print only the changed file paths |
| `view` | `--exclude <glob>` | Exclude paths matching a glob. Repeatable |
| `view` | `-w, --web` | Open the pull request in your browser |
| `view` | `--change-version <number>` | Version to display (default: latest) |
| `view` | `--json <fields>` | Output JSON with the fields you list. Bare `--json` lists the fields |
| `diff` | `--patch` | Display the diff in patch format |
| `diff` | `--name-only` | Print only the changed file paths |
| `diff` | `-e, --exclude <glob>` | Exclude files matching a glob. Repeatable |
| `diff` | `--change-version <number>` | Version to diff (default: latest) |
| `checks` | `--watch` | Watch the checks until they finish |
| `checks` | `--name <name>` | Only checks with a matching name, exact or a glob with `*` and `?`. Repeatable |
| `checks` | `--log <job>` | Print the full log of a finished Origin CI job, named as in the checks list |
| `checks` | `--json <fields>` | Output JSON with the fields you list |

`list`, `status`, `view`, `diff`, `checks`, `requirements`, and `watch` also take `--color <always|never|auto>` (default: `auto`).

### Watch

| Option | Description |
| --- | --- |
| `--until <condition>` | `checks` (default), `merged`, `head:<sha>`, or `comment:<regex>`. `comment:` also matches comments posted before the watch started |
| `--timeout <seconds>` | Give up after this many seconds |
| `-f, --follow` | Keep streaming until you press Ctrl-C instead of exiting when checks settle or the pull request merges or closes |
| `--json <fields>` | Print one object describing how the watch ended: `outcome`, `exitCode`, `status`, `headSha`, `checks`, `comment` |

### Checkout, edit, and lifecycle

| Command | Option | Description |
| --- | --- | --- |
| `checkout` | `-b, --branch <name>` | Local branch name to use (default: the pull request's head ref) |
| `checkout` | `--detach` | Check out with a detached HEAD |
| `checkout` | `-f, --force` | Reset the existing local branch to the latest state |
| `checkout` | `--remote <remote>` | Remote to fetch from (default: `origin`) |
| `checkout` | `--stack` | Fetch and fast-forward every branch in the pull request's stack, then check out this one. Never merges or rebases locally. Same as `origin stack get` |
| `edit` | `-t, --title <title>` | Set a new title |
| `edit` | `-b, --body <body>` | Set a new body |
| `edit` | `-F, --body-file <path>` | Read the new body from a file. Use `-` for stdin |
| `edit` | `--clear-body` | Clear the description. `--body` and `--body-file` refuse an empty body |
| `edit` | `--attach <path>` | Attach a local image or video to the description. Repeatable, up to 50 |
| `edit` | `-B, --base <branch>` | Change the base branch |
| `edit` | `--stack-on <target>` | Stack this pull request on another one, by number or branch |
| `edit` | `--clear-stack` | Remove this pull request's stack parent. Don't use it after a parent merges, because it splits the stack |
| `edit` | `--add-label <name>` | Add a label by name. Repeatable |
| `edit` | `--remove-label <name>` | Remove a label by name. Repeatable |
| `edit` | `--add-reviewer <reviewer>` | Request a review by email, `org/team` slug, full name, or ID. Repeatable or comma-separated |
| `ready` | `--undo` | Convert the pull request back to a draft |
| `close` | `-c, --comment <body>` | Leave a closing comment |
| `reopen` | `-c, --comment <body>` | Add a reopening comment |
| `reopen` | `--reset-base` | Reset the base branch to before this pull request's commits when they're already on it, then reopen |
| `reopen` | `-y, --yes` | Skip the `--reset-base` confirmation |

### Merge

| Option | Description |
| --- | --- |
| `-s, --squash` | Squash the commits into one commit on the base branch. The default when the repository disallows merge commits |
| `-m, --merge` | Create a merge commit. The default when the repository allows merge commits |
| `-t, --subject <text>` | Subject of the merge commit, used verbatim. Single pull request merges only |
| `-b, --body <text>` | Body of the merge commit, used verbatim. Single pull request merges only |
| `-F, --body-file <path>` | Read the merge commit body from a file. Use `-` for stdin |
| `--auto` | Merge once the requirements are met, then return. Turns on auto-merge |
| `--disable-auto` | Turn off auto-merge for this pull request |
| `--downstack` | With `--auto`, also turn on auto-merge for every open pull request below this one in its stack |
| `--expect-head <number>=<sha>` | Refuse the merge unless pull request `<number>` is still at `<sha>`. Repeatable, and covers every stack member the merge lands |
| `--match-head-commit <sha>` | Refuse the merge unless this pull request's head is still `<sha>`. The `gh` spelling of `--expect-head` for the target |
| `--base-ok` | Merge even when the base is the head branch of another pull request: an open one the two aren't stacked on, or one closed without merging |
| `--bypass-rules` | Merge even when rules on the base branch fail, through your ruleset bypass. Never gets you past a rule you can't bypass |

### Reviewers, reviews, and comments

| Subcommand | Description | Usage |
| --- | --- | --- |
| `reviewer list [target]` | List the reviewers requested on a pull request | `origin pr reviewer list` |
| `reviewer request [target]` | Request reviews from users, teams, or service accounts. Re-requests existing reviewers | `origin pr reviewer request -r dana@acme.com` |
| `reviewer remove [target]` | Remove requested reviewers | `origin pr reviewer remove -r acme/platform` |
| `reviewer search <query>` | Find people, teams, and bots who can review, by part of a name or email | `origin pr reviewer search ada` |
| `review dismiss <review-id> [target]` | Dismiss a submitted approval or request for changes | `origin pr review dismiss <review-id> -m "Fixed in the latest version"` |
| `comment edit <comment-id>` | Replace the body of a comment you wrote | `origin pr comment edit <comment-id> -b "Fixed"` |
| `comment delete <comment-id>` | Delete a comment | `origin pr comment delete <comment-id>` |

| Command | Option | Description |
| --- | --- | --- |
| `review` | `-a, --approve` | Approve the pull request |
| `review` | `-r, --request-changes` | Request changes |
| `review` | `-c, --comment` | File the review as a comment |
| `review` | `-b, --body <body>` | Review body text |
| `review` | `-F, --body-file <path>` | Read the review body from a file. Use `-` for stdin |
| `review` | `--change-version <number>` | Version being reviewed (default: latest) |
| `review dismiss` | `-m, --message <reason>` | Why the review no longer applies. Required |
| `comment` | `-b, --body <body>` | Comment body text |
| `comment` | `--path <path>` | Inline comment on a file in the diff (alone, on the whole file) |
| `comment` | `--line <number>` | With `--path`, the line (or last line of a range). Alias `--end-line` |
| `comment` | `--start-line <number>` | With `--line`, first line of a range |
| `comment` | `--side <side>` | With `--path`, `left` (base) or `right` (head, default) |
| `comment` | `--change-version <number>` | Version to comment on (default: latest) |
| `comment` | `-F, --body-file <path>` | Read the comment body from a file. Use `-` for stdin |
| `comment` | `--attach <path>` | Attach a local image or video to the comment. Repeatable, up to 50 |
| `comment` | `--edit-last` | Edit your newest discussion comment |
| `comment` | `--create-if-none` | With `--edit-last`, add a comment when you have none |
| `comment` | `--delete-last` | Delete your newest discussion comment |
| `comment` | `-y, --yes` | With `--delete-last`, skip the confirmation prompt |
| `comment edit` | `-b, --body`, `-F, --body-file` | New comment body |
| `comment delete` | `-y, --yes` | Skip the confirmation prompt |

`reviewer request` and `reviewer remove` take `-r, --reviewer` (required): an email, an `org/team` slug, the full name of a person, team, or bot, or an ID (`user_…`, `grp_…`, `sa_…`); a name shared by several reviewers is refused. Review IDs for `review dismiss` start with `rev_` (from `origin pr view --comments` or `--json reviews`); a bot can dismiss only a review it wrote.

### Review threads

Thread IDs start with `cth_`.

| Subcommand | Description | Usage |
| --- | --- | --- |
| `thread list [target]` | List threads and their resolution state | `origin pr thread list --unresolved` |
| `thread view <thread-id> [target]` | Show one thread with every comment | `origin pr thread view cth_123` |
| `thread resolve <thread-id> [target]` | Resolve a thread | `origin pr thread resolve cth_123` |
| `thread reopen <thread-id> [target]` | Reopen a resolved thread | `origin pr thread reopen cth_123` |
| `thread reply <thread-id> [target]` | Add a comment to a thread | `origin pr thread reply cth_123 -b "Fixed"` |

| Command | Option | Description |
| --- | --- | --- |
| `list` | `--unresolved` | Only show unresolved threads |
| `list` | `-c, --comments` | Print every comment body instead of the opening excerpt |
| `list` | `--change-version <number>` | Only threads filed against this version (default: every version) |
| `list`, `view` | `--json <fields>` | Output JSON with the fields you list, for example `id,resolved,path` |
| `reply` | `-b, --body <body>` | Reply body text |
| `reply` | `-F, --body-file <path>` | Read the reply body from a file. Use `-` for stdin |

## Notes

- `origin pr requirements --json` takes `headSha`, `mergeability`, `gates`, `agenticOwners`, `codeReviewGates`, `approvals`, `ownerRules`, `reviewsOnRecord`; `origin pr view --checks` prints the same under `Review requirements:`. `origin pr watch` can show `Mergeable` and `Merge conflicts` as `not checked`.
- `origin pr merge` also takes `--json <fields>` (`number`, `merged`, `mergedPrNumbers`, `mergeCommitSha`, `bypassedRules`; not with `--auto` / `--disable-auto`). A missing `Auto-merge:` line or `null` `autoMerge` means Origin withheld the state, not that auto-merge is off.
- Pull request commands infer the repository from `ORIGIN_REPO`, then the `origin` git remote. Override with `-R, --repo`.
- Pushing to the head branch snapshots a new version on its own; run `origin pr refresh` only when `origin pr view` or `origin pr checks` still report the previous head commit.
- `origin pr checks` exits `0` when every check passed, `1` when a check failed or there are no checks, and `8` while checks are pending. `--watch` polls every 10 seconds.
- With the default `--until checks`, `origin pr watch` exits `0` when the checks pass or the pull request merges, and `1` when a check fails or it closes.
- Free-text words and phrases aren't searchable yet in `origin pr search`; use qualifiers (e.g. `is:stacked`, `opened-by:agent`). Search reads one namespace at a time (`org:` or `repo:`); results are eventually consistent (about 30 seconds).
- Merging `#N` in a stack lands every open pull request from the stack root through `#N` together, in one commit.
- Scripts that gate on "all threads resolved" can use `origin pr thread list --unresolved --json id | jq length`.
- Source: https://docs.grok.com/build/agents-window/origin/cli/reference/pull-requests (retrieved 2026-12-24)

## Related

- [Commands](./cli-commands.md)
- [Stack commands](./cli-stacks.md)
- [Pull requests](./pull-requests.md)
