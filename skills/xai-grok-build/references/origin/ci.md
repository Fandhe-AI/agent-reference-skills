---
source: https://docs.grok.com/build/agents-window/origin/ci
---

# Origin CI

Origin CI runs checks for repositories hosted on [Origin](./overview.md). You describe jobs in an `origin.ci.ts` file, a TypeScript file that calls `origin()` from `@origin/ci`. When a pull request or push touches the files a job reads, Origin CI runs that job in a Linux sandbox and posts the result as a check on the pull request or commit.

These pages are for engineers adding Origin CI to a repository. To clone a repository faster in another CI system, see [CloneKit CI](./clonekit-ci.md).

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

### How a run works

Origin starts a run when:

- a pull request is opened or reopened, gets a new head commit, or gets a new
  base: it is retargeted, including when the pull request it stacks on merges,
  or the branch it stacks on is rewritten (draft pull requests included), or
- a branch is pushed.

A push to a pull request's base branch does not start a run for that pull
request. Its next run tests the merge with the base as it stands then.

Each run then:

1. Checks out the commit under test. A pull request run uses the merge of the
   pull request into its base branch. A push run uses the pushed commit.
2. Evaluates every `origin.ci.ts` that governs the change. The file runs in an
   interpreter for a subset of TypeScript, with no network, no subprocesses,
   and no environment variables. It may import `@origin/ci` and helper files
   by relative path, nothing else.
3. Selects the jobs whose `inputs` intersect the changed files and the jobs
   whose definition changed, plus the jobs linked to those through `needs`.
4. Runs each selected job in a fresh Linux sandbox, with the checkout at
   `/workspace`, and reports each job as a check.

### Pages

- [Get started](./ci-getting-started.md): write a first `origin.ci.ts`, choose triggers, check it before you rely on it, and find the results on a pull request.
- [Choosing which jobs run](./ci-choosing-jobs.md): path-scoped `inputs`, `needs` and groups, conditional jobs, monorepo `packages`, and run concurrency.
- [Inside a job](./ci-job-environment.md): images and pinning, the git checkout, step shell semantics, resources, and timeouts.
- [Network access](./ci-network-access.md): the `egress` allow list and raw TCP.
- [Cloud credentials with OIDC](./ci-oidc.md): short-lived cloud credentials in place of stored keys.
- [Results, logs, and reruns](./ci-results-and-reruns.md): reading checks, the CI pages and logs, custom spans, debugging failures, re-running, and cancelling.
- [Caching, outputs, and other features](./ci-caching-and-outputs.md): the action cache, outputs between jobs, Cloud Agent environments, and builtin steps.
- [Limits](./ci-limits.md): which jobs Origin CI refuses, using Docker, and size and time limits.
- [Config reference](./ci-config-reference.md): every key a config, job, and step can set.

### Migrating an existing pipeline

Port existing CI one check at a time: write the job, run it on a pull request beside the old check, and compare the two before you remove the old one.

## Notes

- Source: https://docs.grok.com/build/agents-window/origin/ci (retrieved 2026-12-23)

## Related

- [origin index](./README.md)
