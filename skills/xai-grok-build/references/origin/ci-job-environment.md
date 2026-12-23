---
source: https://docs.grok.com/build/agents-window/origin/ci/job-environment
---

# Inside a job

Every job runs in a fresh Linux amd64 sandbox with the checkout at `/workspace`. This page covers what you control inside it: the image, the git checkout, how steps run, and the resources the job reserves. For the network, see [Network access](./ci-network-access.md). For cloud credentials, see [Cloud credentials with OIDC](./ci-oidc.md).

## Signature / Usage

### Images and pinning

- **Omit `image`** to use the managed default image, the same Ubuntu image
  Cloud Agents boot, with common compilers and language runtimes. Its Node
  install is put on `PATH` for you.
- **A tag**, such as `node:22` or `acme/tool:1`, must name a public Docker Hub
  image. When the run is prepared, Origin records the digest the tag points
  to. The job, its check, and its cache key all use that digest, and the
  compiler warns `unpinned-image` because the tag can point somewhere else on
  the next run.
- **A digest pin**, `name@sha256:<64 hex digits>`, runs exactly that image and
  raises no warning. A digest pin from another public registry is used as
  written.

Private images are not supported. A nested config can set a default `image`
for all of its jobs.

To boot from a Cloud Agent environment instead of an image, see
[Cloud Agent environments](./ci-caching-and-outputs.md#cloud-agent-environments).

### The checkout

`/workspace` holds a real git repository: `.git` has the default branch's
history and `HEAD` detached at the commit the run tests, so `git log`,
`git ls-files`, blame and `git diff` work. On a pull request that commit is
the merge of your branch into its base, so `git diff HEAD^1` is the pull
request's change. Files carry the commit's time. `.git` names no remote and
holds no credential.

A job with narrow `inputs` still gets the whole commit's history and index;
files outside its inputs are listed but not written. Because `.git` lets a job
read the commit, the commit is part of its cache key, so it is restored only
on the same commit. A job that never reads git can opt out and keep hitting
the cache across commits that leave its inputs unchanged:

```typescript
lint: { inputs: ["src/**"], egress: { allow: [] }, checkout: { git: false }, steps: ["npm run lint"] },
```

Without `.git`, a job with narrow `inputs` gets files dated 1970.

#### Building the pull request head

A pull request's checks report on its head and test the merge. A job that
must build or deploy the head itself, as a preview deploy does, can add a
worktree at `ctx.headCommit` and work there. On a pull request that commit is
also `HEAD^2`, the merge's second parent.

```typescript
origin((ctx) => ({
  on: { pull_request: { actions: ["opened", "synchronize", "reopened"] } },
  jobs: {
    "preview-deploy": {
      inputs: ["**"],
      env: { DEPLOY_COMMIT: ctx.headCommit ?? "" },
      steps: [
        'git worktree add --detach /tmp/head "$DEPLOY_COMMIT"',
        "cd /tmp/head && ./scripts/deploy-preview.sh",
      ],
    },
  },
}));
```

Add a worktree instead of running `git checkout` in `/workspace`, where the
files outside a job's `inputs` stay unwritten. The job needs `.git`, so it
can't set `checkout: { git: false }` or have empty `inputs`.

#### The commits a push added

`ctx.beforeCommit` is the tip before the push that started the run, GitHub's
`before`, and `ctx.headCommit` is the tip that push left, GitHub's `after`. On a
push run they are the branch's tip before and after the push. On a pull request
run they are the pull request's head before and after its latest push, as on
GitHub's `synchronize` event; `ctx.commit` is the merge. A job that must look at
every commit a push added, such as a secret scan, ranges over
`before..headCommit`. When the push fast-forwarded, `.git` holds the previous
tip and every commit after it, on push and pull request runs alike.

When more pushes land before Origin starts a run, the run tests the newest tip.
A push run keeps `ctx.beforeCommit` at the tip from before the push that started
it, so `before..headCommit` covers the later pushes too. A later push's event
joins that run while it is pending or running; once the run has ended, the event
starts a new run of the same commit with that push's own previous tip. A pull
request run takes the head from before the latest push, so the earlier pushes'
commits fall outside its range.

Check that the previous tip is there before ranging from it, because these
cases leave nothing to range from:

- A push that creates the branch: `ctx.beforeCommit` is all zeros.
- A force push or a rebase: `ctx.beforeCommit` is the replaced commit, which
  `.git` may not hold.
- No push started the run: an opened or reopened pull request, or a base change
  that runs with action `edited`. `ctx.beforeCommit` is unset.
- A re-run of a push run copies the previous tip of the run it repeats, so a
  re-run of a run that recorded none leaves `ctx.beforeCommit` unset. A pull
  request re-run runs at the current head and keeps the action of the run it
  repeats: re-running a `synchronize` run gives that head's previous head, and
  re-running an `opened` or `reopened` run gives none.

```typescript
origin((ctx) => ({
  on: { pull_request: true, push: { branches: ["main"] } },
  concurrency: { group: "main", cancelInProgress: false },
  jobs: {
    "secret-scan": {
      inputs: ["**"],
      env: { BEFORE: ctx.beforeCommit ?? "", AFTER: ctx.headCommit ?? "" },
      steps: [
        [
          'if [ -n "$BEFORE" ] && git cat-file -e "$BEFORE^{commit}" 2>/dev/null; then',
          '  range="$BEFORE..$AFTER"',
          "else",
          '  range="-n 1 $AFTER"',
          "fi",
          "gitleaks git --log-opts=\"$range\" .",
        ].join("\n"),
      ],
    },
  },
}));
```

`cancelInProgress: false` lets every push's run finish. Otherwise a newer push
cancels the run in progress, and the newer run ranges from the cancelled
push's tip, so the cancelled push's commits are never looked at.

## Options / Props

### Steps and the shell

Steps start at the checkout root. A job's `workingDirectory` applies to every
step that does not set its own, and a step's `workingDirectory` applies to that
step only. Both are paths from the checkout root, not from the config's
directory.

Each step runs as its own non-login `sh -ec`:

- The step stops at the first failing command, and a pipeline reports the
  status of its last command.
- `cd`, `export`, and shell variables end with the step. Files persist,
  including under `/tmp`.
- A multiline `run` string is one step.

To hand values to later steps, append to the files the sandbox names in
`$ORIGIN_CI_ENV` and `$ORIGIN_CI_PATH`:

- Each `NAME=value` line in `$ORIGIN_CI_ENV` becomes an environment variable
  in later steps, but not in the step that wrote it. For a multiline value,
  write `NAME<<END`, the value's lines, then `END`.
- Each directory line in `$ORIGIN_CI_PATH` is prepended to `PATH` for later
  steps.
- `ORIGIN_CI_ENV`, `ORIGIN_CI_PATH`, and names starting with `ORIGIN_SECRET_`
  are reserved.

These steps exercise each rule:

```typescript
steps: [
  {
    run: 'echo \'FOO=from-env\' >> "$ORIGIN_CI_ENV"\necho "same:${FOO-unset}"',
  },
  'echo "$FOO"',
  {
    run: "mkdir -p bin\nprintf '%s\\n' '#!/bin/sh' 'echo from-path' > bin/from-path\nchmod +x bin/from-path\nprintf '%s\\n' \"$PWD/bin\" >> \"$ORIGIN_CI_PATH\"",
  },
  "from-path",
  "cd /tmp",
  "pwd",
  "mkdir -p nested",
  { run: "pwd", workingDirectory: "nested" },
  { run: 'echo "$STEP_ONLY"', env: { STEP_ONLY: "only-here" } },
  { run: "false | true", shell: "bash -o pipefail", continueOnError: true },
  { run: "sleep 30", timeout: "1s", continueOnError: true },
],
```

The first step prints `same:unset` and the next one prints `from-env`. The
`pwd` after `cd /tmp` prints `/workspace` again.

Step options:

- `env` sets variables for that step's process only.
- `shell` replaces `sh`. `bash -o pipefail` runs the step as
  `bash -o pipefail -ec`.
- `timeout` kills the step after a number of seconds or a duration such as
  `"30s"`, `"5m"`, or `"1h"`. The image must have the `timeout` command.
- `continueOnError: true` lets later steps run after this one fails. Its
  `$ORIGIN_CI_ENV` and `$ORIGIN_CI_PATH` lines still apply.

A job-level `env` applies to every step. Its values are literal strings, so
`"$PWD/.cache"` stays those characters, and they are part of the cache key.
Never put a secret in `env`.

Every job starts with `CI=true`, the variable GitHub Actions sets for every
job, which package managers and test runners read to tell a CI run from a
local one. With it, for example, `pnpm install` fails when `pnpm-lock.yaml` is
out of step with `package.json` instead of rewriting the lockfile. To give a
job another value, set `CI` in its `env`; a step's `env` changes it for that
step.

Tools that a step installs should go under `/tmp`; on the default image,
creating directories under `/opt` fails with `Permission denied`. Add the tool's directory to
`$ORIGIN_CI_PATH` so later steps find it.

### Resources and timeouts

```typescript
platform: { cpu: 2, memory: "4Gi", disk: "32Gi" },
timeout: "30m",
```

`cpu` is a core count, and `memory` and `disk` are byte quantities. Each one
you omit gets the fleet default: 2 cores, 4 GiB of memory, and 32 GiB of
disk. Asking for more than a job needs can hold back other jobs. Every job runs on
Linux on `amd64`.

A job's `timeout` takes the same forms as a step's. Every run also has a
six-hour limit, which ends any job still running, with or without its own
`timeout`. A job that runs out of time reports `Timed out`.

## Notes

- The examples are reproduced as written in the source. Some narrow `inputs` lists show only the source directories; in a real configuration, also list the files each command reads, such as `package.json`, a lockfile or a `Makefile`.
- Source: https://docs.grok.com/build/agents-window/origin/ci/job-environment (retrieved 2026-12-23)

## Related

- [origin index](./README.md)
