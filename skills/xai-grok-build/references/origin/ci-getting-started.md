---
source: https://docs.grok.com/build/agents-window/origin/ci/getting-started
---

# Get started with Origin CI

Add an `origin.ci.ts` to a repository, choose which events start it, and read the results on a pull request. See [Origin CI](./ci.md) for how a run works.

## Signature / Usage

### Write a first `origin.ci.ts`

Put the file next to the code it tests. In a repository without a root
`origin.ci.ts`, Origin CI loads only the configs at or above the changed
files. A config at `apps/web/origin.ci.ts` is therefore considered only when a
change touches something under `apps/web/`, and its job ids are prefixed with
the directory: the `test` job below reports as `apps/web.test`.

```typescript
import { origin } from "@origin/ci";

origin({
  on: { pull_request: true, push: { branches: ["main"] } },
  jobs: {
    test: {
      image: "node:22",
      inputs: ["src/**", "package.json"],
      egress: { allow: [] },
      workingDirectory: "apps/web",
      steps: ["node --test"],
    },
  },
});
```

What each field does:

- `on` picks the events that start a run. See [Triggers](#triggers-on) below.
- `jobs` is a record whose keys are the job ids. A job's optional `name` is a
  display label only.
- `image` is the container image. Omit it to use the managed default image, an
  Ubuntu image with common compilers and runtimes. A tag such as `node:22` is
  pinned to a digest when the run is prepared.
- `inputs` are globs relative to the config's directory. They decide when the
  job runs and which files are in its sandbox. Leave them out and the job sees
  its whole directory, runs on every change under it, and is never cached.
- `egress: { allow: [] }` closes the network. Together with `inputs` that makes
  the job eligible for the action cache. Leave `egress` out when a step needs
  to download packages.
- `workingDirectory` is a path from the checkout root, not from the config's
  directory. Every job starts at the checkout root unless you set it.
- `steps` run in order. Each step is its own `sh -ec`, so `cd` and `export`
  end with the step.

A job that installs packages needs the registry. This one installs pnpm, so it
opens the network to the npm registry only:

```typescript
import { origin } from "@origin/ci";

// apps/web/origin.ci.ts. Steps start at the checkout root, not this directory.
const packageDir = "apps/web";

origin({
  jobs: {
    test: {
      image: "node:22",
      inputs: ["src/**", "package.json", "pnpm-lock.yaml"],
      // node:22 ships corepack, not pnpm. The prepare downloads pnpm from the registry.
      egress: { allow: ["registry.npmjs.org"] },
      steps: [
        "corepack enable",
        "corepack prepare pnpm@9.15.9 --activate",
        { run: "pnpm install --frozen-lockfile", workingDirectory: packageDir },
        { run: "pnpm test", workingDirectory: packageDir },
      ],
    },
  },
});
```

## Options / Props

### Triggers (`on`)

`on` takes a list of event names or a map with filters. The map form lets you
filter by branch, path, or pull request action:

```typescript
on: {
  pull_request: { branches: ["main"] },
  push: { branches: ["main", "releases/**"] },
}
```

- `pull_request.branches` matches the pull request's base branch.
  `push.branches` matches the branch that was pushed.
- In branch and path globs, `*` matches within one path segment and `**`
  matches any depth, so `releases/**` covers `releases/2026/10`.
- Each event also accepts `branchesIgnore`, `paths`, and `pathsIgnore`.
  `pull_request` also accepts `actions`: `opened`, `synchronize`, `reopened`,
  and `edited`, which names a run whose pull request only got a new base
  after a run of its head finished. GitHub's
  `types: [opened, synchronize, reopened]` becomes
  `actions: ["opened", "synchronize", "reopened"]` and skips those runs too,
  so the head's checks keep the verdict they had against the previous base.
- `true` subscribes to every instance of the event, and `on: []` never runs.
- Omitting `on` subscribes to every event, which includes pushes to every
  branch. Set it explicitly.
- A nested config that omits `on` follows the root config that lists it in
  `packages`. With no root config, it subscribes to every event.

Origin starts runs for `pull_request` and `push` events only.

`on` decides whether a run starts at all. Which jobs run inside it is decided
by `inputs` and by code in the config; see
[Choosing which jobs run](./ci-choosing-jobs.md).

### Check a config before you rely on it

Open a pull request that adds or changes the `origin.ci.ts`. A config that
doesn't compile fails the **Origin CI** rollup check, which carries the
compiler's message, and a config that compiles posts one check per selected
job, so the checks list shows which jobs the change runs. A job you add runs on
that pull request even when nothing in its `inputs` changed, because its
definition did.

Keep these in mind when you write the file:

- `@origin/ci` isn't published to npm. Origin CI supplies it when it evaluates
  the file, so a config needs no package installed, but your editor and type
  checker can't resolve the import. If your repository type-checks every `.ts`
  file, exclude `origin.ci.ts` from `tsconfig.json`.
- Origin CI ignores a key it doesn't read, so a misspelled key has no effect and
  the run shows no warning. Check key names against the
  [config reference](./ci-config-reference.md).

### See the results

Each run posts a rollup check named **Origin CI**, or **Origin CI (push)** for a
push run, and one check per job named by its job id, such as `apps/web.test`.
A run that selects no jobs posts no checks, apart from the `skipped` checks of
jobs that set
[`reportWhenUnselected`](./ci-choosing-jobs.md#required-checks-on-every-pull-request).

Open the pull request's **Checks** tab on [cursor.com/codebase](https://cursor.com/codebase), or use the
[Origin CLI](./cli-install.md):

```bash
origin pr checks <number> --watch
origin pr checks <number> --name 'apps/web.*'
origin pr checks <number> --log apps/web.test
```

`--watch` polls until every check finishes. `--name` keeps only the checks
whose name matches, exactly or as a glob with `*` and `?`, and you can repeat
it. `--log` prints the full log of a finished job, named as in the checks
list. Push runs are under the repository's **Settings > CI** tab; see
[The CI pages](./ci-results-and-reruns.md#the-ci-pages).

A job's check says how it ended, such as `Passed` or `Exit code 1`, how long
each step took, and the last 48 KiB of its log. When the config doesn't
compile, the rollup check fails before any job runs and carries the compiler's
message.

A new push to the pull request replaces the run in progress. Closing or merging
the pull request cancels it, and you can
[cancel a run or one job](./ci-results-and-reruns.md#cancelling) from its page.

## Notes

- Source: https://docs.grok.com/build/agents-window/origin/ci/getting-started (retrieved 2026-12-23)

## Related

- [origin index](./README.md)
