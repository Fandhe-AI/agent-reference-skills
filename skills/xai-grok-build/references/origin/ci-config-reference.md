---
source: https://docs.grok.com/build/agents-window/origin/ci/config-reference
---

# Config reference

Every key an `origin.ci.ts` can set, in one place. Each key links to the page
that explains it, and [Limits](./ci-limits.md) lists the jobs Origin CI refuses.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/origin/ci/getting-started, a first `origin.ci.ts`:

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

## Options / Props

### Unknown keys

Origin CI ignores a key it does not read, so a misspelled key has no effect and
the run shows no warning. Check key names against the tables below.

### `origin({ ... })`

| Key                | What it does                                                                                             |
| ------------------ | -------------------------------------------------------------------------------------------------------- |
| `jobs`             | The jobs, as a record keyed by job id or an array of jobs with `id`.                                     |
| `on`               | Which events start a run. [Triggers](./ci-getting-started.md#triggers-on).                                    |
| `packages`         | Globs of child `origin.ci.ts` files this file owns, or `{ glob, isolate }` entries. [Monorepos](./ci-choosing-jobs.md#monorepos-and-packages). |
| `concurrency`      | `{ group, cancelInProgress }` for runs. Root file only. [Run concurrency](./ci-choosing-jobs.md#run-concurrency). |
| `image`            | Default image for jobs in this file that set none. Package files only.                                   |
| `agentEnvironment` | Default Cloud Agent environment. [Cloud Agent environments](./ci-caching-and-outputs.md#cloud-agent-environments). |
| `version`          | Language version, `YYYYMMDD`. [Language version](./ci-caching-and-outputs.md#language-version).                |

### Job keys

| Key                | What it does                                                                                             |
| ------------------ | -------------------------------------------------------------------------------------------------------- |
| `steps`            | Commands, one shell each. [Steps and the shell](./ci-job-environment.md#steps-and-the-shell).                 |
| `image`            | The job's image. [Images and pinning](./ci-job-environment.md#images-and-pinning).                            |
| `agentEnvironment` | Boot from a Cloud Agent environment instead of `image`.                                                  |
| `inputs`           | Files the job reads; makes it cacheable and path-scoped. [Inputs](./ci-choosing-jobs.md#inputs-are-the-path-filter). |
| `selectOn`         | Globs that select the job in place of `inputs`; `inputs` stay the checkout. [selectOn](./ci-choosing-jobs.md#selecting-on-other-files-with-selecton). |
| `outputs`          | Files the job writes for later jobs. [Outputs](./ci-caching-and-outputs.md#outputs-between-jobs).             |
| `needs`            | Jobs or groups to wait for. [Dependencies](./ci-choosing-jobs.md#dependencies-with-needs).                    |
| `afterNeeds`       | `"finished"` runs the job whatever its needs ended as. [Running after a job fails](./ci-choosing-jobs.md#running-after-a-job-fails). |
| `group`            | Fan-out name that `needs` can wait on.                                                                   |
| `platform`         | `{ cpu, memory, disk, capabilities }`. [Resources](./ci-job-environment.md#resources-and-timeouts). |
| `timeout`          | Seconds or `"30s"`, `"5m"`, `"1h"`.                                                                      |
| `env`              | Literal environment for every step; part of the cache key.                                               |
| `egress`           | `{ allow, mode, reproducible, tcp }`. [Egress](./ci-network-access.md).                               |
| `checkout`         | `{ git: false }` leaves `.git` out of the checkout. [The checkout](./ci-job-environment.md#the-checkout).      |
| `workingDirectory` | Directory, from the checkout root, for steps that set none.                                              |
| `allowFailure`     | A failure does not fail the run. [Results](./ci-results-and-reruns.md#jobs-that-dont-fail-the-run).            |
| `alwaysRun`        | Never cached.                                                                                            |
| `runOnEmptyPush`   | Runs on a push that changed no files. [Empty pushes](./ci-choosing-jobs.md#pushes-that-change-no-files).      |
| `reportWhenUnselected` | `"skipped"` posts a skipped check when a run doesn't select the job. [Required checks](./ci-choosing-jobs.md#required-checks-on-every-pull-request). |
| `optional`         | With `alwaysRun: false`, the job exists but is not scheduled.                                            |
| `name`             | Display label. Not used for `needs` or caching.                                                          |
| `kind`             | `action` (default) or `deploy`. A `deploy` job is never cached.                                         |
| `id`               | Job id in the array form of `jobs`.                                                                      |
| `secrets`          | Secret names.                                                |
| `oidc`             | `{ audience, aws: { roleArn, sessionTags }, tokens }`. [OIDC](./ci-oidc.md). |
| `capabilities`     | `["docker"]` starts a Docker daemon for the job. [Docker](./ci-limits.md#docker). |

### Step keys

A string step is a shell command. An object step is one of:

- `{ run, shell, env, workingDirectory, timeout, continueOnError }`, a shell
  step. [Steps and the shell](./ci-job-environment.md#steps-and-the-shell).
- A builtin step from `@origin/ci`, such as `pnpmInstall()`.
  [Builtin steps](./ci-caching-and-outputs.md#builtin-steps).

## Notes

- Source: https://docs.grok.com/build/agents-window/origin/ci/config-reference (retrieved 2026-12-23)

## Related

- [origin index](./README.md)
