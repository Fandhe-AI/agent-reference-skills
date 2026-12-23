---
source: https://docs.grok.com/build/agents-window/origin/ci/choosing-jobs
---

# Choosing which jobs run

Three things decide which jobs a run contains: the config files Origin CI
loads, the code in those files, and each job's `inputs`.

## Signature / Usage

### Inputs are the path filter

A job is selected when any of these holds:

- one of its `inputs` matches a changed file,
- its evaluated definition differs from the base commit's (editing a job's
  steps reruns it; a comment-only edit to the config does not), or
- a job it `needs`, or a job that `needs` it, is selected.

Input globs are relative to the config's directory, with one exception:
`"**"` always means the whole repository. From `apps/web/origin.ci.ts`,
`src/**` means `apps/web/src/**`. In globs, `*` stays within one path segment,
`**` crosses directories, and `{a,b}` picks alternatives.

Inputs also decide what the sandbox contains. Only files that match a job's
inputs are checked out, so a command that reads an undeclared file fails. When
a job leaves `inputs` out:

- in a nested config, it gets the config's whole directory and runs on every
  change under it;
- in a root config, it gets the whole repository and runs on every change.

Neither form is ever cached. Declare inputs to get tight selection and cache
hits.

A root config can share one input list between the jobs that test one app:

```typescript
const apiInputs = [
  "apps/api/src/**",
  "apps/api/package.json",
  "apps/api/pnpm-lock.yaml",
  "packages/db/**",
];
```

A job in a nested config that needs sibling packages, the root lockfile, or
root configuration can set `inputs: ["**"]` to check out the whole commit. In
a repository without a root config, that job is still only considered when a
change touches its directory. Its cache key is the commit itself, though, so
it only hits the cache when nothing in the repository changed. Any narrower
glob is listed when the run is prepared, and a glob that matches more paths
than Origin can list fails the run.

`alwaysRun: true` keeps a job out of the action cache. It does not override
the path filter.

## Options / Props

### Selecting on other files with `selectOn`

`selectOn` takes the place of `inputs` in the first rule above: the job is
selected when one of its `selectOn` globs matches a changed file. `inputs`
still decide the checkout and the cache key, so a job can run on every change
while checking out only the files it reads:

```typescript
jobs["codeowners-check"] = {
  selectOn: ["**"],
  inputs: ["ORIGIN_CODEOWNERS", "tools/codeowners/**"],
  steps: ["tools/codeowners/check"],
};
```

`selectOn` globs are relative to the config's directory, like `inputs`, and
`"**"` is the whole repository. A change to the job's definition still selects
it, and `needs` still adds the jobs around it. In a repository without a root
config, a nested config is only loaded when a change touches its directory, so
a job that must see every change belongs in the root config. `selectOn` only
matches changed files, so a pull request that changes none doesn't select the
job.

### Pushes that change no files

A push whose commits change no files, such as an empty commit, matches no
job's inputs, so by default its run has no jobs. Set `runOnEmptyPush: true`
on a job that should run anyway, such as a deploy you want to repeat without
a code change:

```typescript
jobs.deploy = {
  needs: ["build"],
  runOnEmptyPush: true,
  steps: ["sh ./deploy production"],
};
```

On such a push the jobs that set it are selected, and `needs` adds the jobs
they wait for and the jobs that wait for them, as it does on any other
change. On a push that changes files, `runOnEmptyPush` has no effect, and
pull requests ignore it. A job the action cache can restore is restored
instead of run; add `alwaysRun: true` to run it every time. In a repository
without a root `origin.ci.ts`, Origin CI loads configs from the changed
files, so a push that changes none loads no config and runs nothing.

### Required checks on every pull request

A run posts no check for a job it doesn't select, so a ruleset that requires
the job's check waits forever on a change that doesn't touch its inputs. Set
`reportWhenUnselected: "skipped"` on the job, and a run that starts without
selecting it posts its check as `skipped`, titled `Not selected`. A required
check counts `skipped` as passing. Deploy jobs can't set it,
because their check would pass without the job deciding anything.

```typescript
jobs["schema-check"] = {
  inputs: ["schema/**", "Makefile"],
  reportWhenUnselected: "skipped",
  steps: ["make schema-check"],
};
```

The job still runs, with its usual checkout, whenever its inputs change. A
run that `on` doesn't start posts nothing, including this check.

To run the job on every pull request instead, without checking out the whole
repository, set [`selectOn: ["**"]`](#selecting-on-other-files-with-selecton)
and keep `inputs` narrow.

The config comes from the pull request, so its author can remove the job or
change its inputs. Treat a required Origin CI check as a guard against
mistakes, not against a hostile author.

### Dependencies with `needs`

`needs` lists job ids that must finish before a job starts. Inside a nested
config, a bare id such as `build` finds the job of that name in the same file.
Use the full id to depend on a job from another config:

```typescript
jobs.staging = {
  needs: ["api-image", "apps/web.test"],
  inputs: ["deploy"],
  steps: [{ run: "sh ./deploy staging", workingDirectory: checkoutDir }],
};
```

A job starts once every job it needs has passed, been restored from the
cache, or failed with `allowFailure: true`. Otherwise it is skipped. `needs`
orders jobs; it does not move files between them. Use
[outputs](./ci-caching-and-outputs.md#outputs-between-jobs) for that.

To wait for a fan-out, give each leg the same `group` and name the group in
`needs`. A loop builds the legs:

```typescript
for (const shard of SHARDS) {
  jobs.push({
    id: `e2e/linux-${shard}`,
    name: `e2e (linux, shard ${shard})`,
    group: "e2e",
    inputs: ["apps/**"],
    steps: [`echo linux shard ${shard}`],
  });
}
jobs.push({ id: "e2e-report", needs: ["e2e"], steps: ["echo e2e-report"] });
```

A group name may not also be a job id.

#### Running after a job fails

Set `afterNeeds: "finished"` on a job that should run once its needs end,
whatever their results, such as a job that records state or sends a notice
after a deploy:

```typescript
jobs.inventory = {
  needs: ["deploy"],
  afterNeeds: "finished",
  steps: ["sh ./refresh-inventory"],
};
```

`inventory` then starts after `deploy` passes, fails, times out, or is skipped
because a job before it failed. `deploy` keeps its own result: its check shows
the failure, and the run still fails. This is what `if: ${{ !cancelled() }}` does in
GitHub Actions. To keep a failure out of the run's result instead, set
`allowFailure: true` on the job that fails; that is GitHub's
`continue-on-error`.

Three limits apply:

- The job is cancelled when the run is cancelled or replaced by a newer one, and
  when a person cancels a job before it.
- The job waits with a need that is waiting for approval.
- The job gets outputs only from needs that passed, since a job that fails publishes
  none. A `{ from }` input on a need that failed is missing.

A job that needs `inventory` and leaves `afterNeeds` at its default,
`"passed"`, is still skipped after `deploy` fails, even when `inventory`
passes. Set `afterNeeds: "finished"` on that job too if it should run.

### Conditional jobs

Jobs have no `when` field; the compiler rejects one. To run a job only for
some events, pass `origin()` a function of the event context and leave the job
out of the returned `jobs` when it should not run:

```typescript
import { origin, type EvalCtx, type JobSpec } from "@origin/ci";

origin((ctx: EvalCtx) => {
  const jobs: Record<string, JobSpec> = {
    test: { inputs: ["src/**", "Makefile"], steps: ["make test"] },
  };
  if (ctx.event === "push" && ctx.branch === "main") {
    jobs.publish = { needs: ["test"], inputs: ["src/**", "Makefile"], steps: ["make publish"] };
  }
  return { on: { pull_request: true, push: { branches: ["main"] } }, jobs };
});
```

The context carries `event`, `branch`, `base`, `commit`, `headCommit`,
`beforeCommit`, `repo`, `paths` (the changed files), and `action` for pull
requests. On a pull request, `branch` is the head branch, not the base, so test
`event` as well when you mean "a push to `main`". `commit` is the commit the run
tests, which on a pull request is the merge into its base, and `headCommit` is
the pull request's head commit ([building the head](./ci-job-environment.md#building-the-pull-request-head)).
On a push both name the pushed commit. `beforeCommit` is the tip before the push
that started the run: the branch's tip on a push, the pull request's head before
its latest push on a pull request ([the commits a push added](./ci-job-environment.md#the-commits-a-push-added)).
The function runs again for every event, so the graph can differ between
events.

Two more helpers from `@origin/ci` read the checkout at evaluation time:
`exists(path)` and `glob(pattern)`. Both take paths from the repository root,
and `exists` refuses a path outside a nested config's own directory. This
`apps/web/origin.ci.ts` adds an `e2e` job only when the app has an e2e suite:

```typescript
import { exists, origin, type JobSpec } from "@origin/ci";

const jobs: Record<string, JobSpec> = {
  test: { image: "node:22", inputs: ["src/**", "package.json"], steps: ["npm test"] },
};
if (exists("apps/web/e2e/smoke.ts")) {
  jobs.e2e = { image: "node:22", inputs: ["src/**", "e2e/**", "package.json"], steps: ["npm run e2e"] };
}

origin({ jobs });
```

Importing `ctx` from `@origin/ci` still works but is deprecated, and the
compiler warns with `deprecated-injected-ctx`. Take the context from the
function argument instead.

### Monorepos and `packages`

How Origin CI finds config files depends on whether the repository has a root
`origin.ci.ts`:

- **No root config.** Origin CI loads the configs at or above the changed
  files, plus any config that owns a job another loaded job `needs`. A config
  in a sibling directory is not opened.
- **A root config.** The root file is the workspace. It runs its own `jobs`
  and loads only the files its `packages` globs list, for example
  `packages: "apps/*/origin.ci.ts"`. Without `packages` it loads no other
  file. Adding a root config to a repository therefore changes discovery for
  every nested config in it.

Either way, a nested file's job ids are prefixed with its directory
(`apps/web.test`), its jobs default to its directory as inputs, and it may set
its own `on`. It can also set a default `image` for its jobs. One config file
may not import another; connect them with `needs`.

A file the root lists is strict: if it doesn't compile, the whole run fails
and none of the root's jobs start. To keep one file's errors to itself, list
it with `isolate`:

```typescript
origin({
  packages: [{ glob: "ci/origin.ci.ts", isolate: true }],
  jobs: { /* ... */ },
});
```

When that file doesn't compile, the run gets one failing check named after
it, `ci/origin.ci.ts`, whose log has the error, and every other job runs as
usual. Like a job with `allowFailure: true`, that check doesn't count toward
the run's result. It appears on every run, whatever the change touched, until
the file is fixed. A job in another file that `needs` one of its jobs still fails
the whole run. A file another entry lists without `isolate` stays strict.

### Run concurrency

On push runs, a newer push to the same branch cancels the run already in
progress. A root config can change that with a `concurrency` block, which
takes a `group` name and `cancelInProgress` (`true` by default):

```typescript
origin({
  concurrency: { group: "main", cancelInProgress: false },
  jobs: { /* ... */ },
});
```

With `cancelInProgress: false`, runs in the group run side by side. A group
covers pushes to one branch only, so pushes to another branch never join or
cancel it, whatever group name they set. Pull request runs ignore this block:
a new head always replaces the previous run.

## Notes

- Adapted (not in the official docs): `"Makefile"` or `"package.json"` was added to the `inputs` of the `schema-check`, `test`, `publish` and `e2e` examples, so that the command finds the files it reads.
- Source: https://docs.grok.com/build/agents-window/origin/ci/choosing-jobs (retrieved 2026-12-23)

## Related

- [origin index](./README.md)
