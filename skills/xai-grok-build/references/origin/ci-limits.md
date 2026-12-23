---
source: https://docs.grok.com/build/agents-window/origin/ci/limits
---

# Limits

Origin CI checks every job before it starts, and caps the size and duration of
runs and jobs. This page lists those checks and limits.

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

### Jobs Origin CI refuses

Before a job starts, Origin checks it against this list. A job that has any of
these fails during setup:

| Job has                                                                  | What to do instead                                                     |
| ------------------------------------------------------------------------ | ---------------------------------------------------------------------- |
| an output glob that covers the whole workspace                           | Name the directories the job produces.                                 |
| an `egress.allow` entry that is not a plain host name, in block mode     | List exact host names.                                                 |

The job's check reads `Infrastructure failure`. Jobs that don't `needs` it keep
running. Jobs that do are skipped.

### Docker

A job that sets `capabilities: ["docker"]` gets a Docker daemon. Origin starts it
from the job's own image before its first step, so the image must have `dockerd` and `docker` on its
`PATH`. The default image has neither: set `image`, for example to a pinned
`docker:<version>-dind`, and add the AWS CLI or gcloud if the job logs in to a
cloud registry. A job whose image has no daemon fails during setup and says so.

- The job's sandbox runs privileged, inside its own VM, and the daemon keeps
  its images on a separate disk the size of the job's disk.
- Every job starts with an empty image store; nothing is cached between jobs.
- In block egress mode, list every registry host the job pulls from or pushes
  to, including Docker Hub's for its base images.
- Containers the job starts do not see its OIDC token files unless the job
  mounts them or passes one as a build secret.

The built-in `ecrPublishJob()` and `gcpPublishJob()` request the `docker`
capability, and `ecrPush()` and `artifactPush()` run `docker push`, so they
need it too. To push without a Docker daemon, write a job with `oidc` whose
steps push with a tool such as `crane`.

### Errors that stop the whole run

These fail the run while Origin prepares it, before any job starts. The rollup
check carries the message.

- an `image` tag that is not on Docker Hub, or a private Docker Hub image;
- an `agentEnvironment` that does not belong to the repository's owner, does
  not save exactly this repository, or has no successful build;
- a `when` field on a job (see [Conditional jobs](./ci-choosing-jobs.md#conditional-jobs));
- both `image` and `agentEnvironment` on one job;
- split-tree keys under `on.pull_request`, such as `config` or `checkout`;
- a `needs` entry that names no job, or a dependency cycle;
- two jobs with the same id, or a `group` name that is also a job id.

### Events

Origin starts runs for pull requests and branch pushes only. See
[Triggers](./ci-getting-started.md#triggers-on).

### Size and time limits

| What                                    | Limit                                      |
| --------------------------------------- | ------------------------------------------ |
| Changed files in a pull request or push | 20,000                                     |
| Each `origin.ci.ts` file's evaluation   | 2 seconds and 1,000,000 steps              |
| Compiling all config files in a run     | 30 seconds                                 |
| One `origin.ci.ts` file                 | 2 MiB                                      |
| Selected jobs in one run                | 256                                        |
| Jobs running at once in one repository  | 40 by default                              |
| A job's wait for a slot                 | 1 hour, then `Timed out waiting to run`    |
| One run, including every job            | 6 hours                                    |
| One job's outputs                       | 64,000 files, 64 MiB per file, 1 GiB total |
| One job's log                           | 64 MiB; later output is dropped            |
| Job id                                  | 255 bytes, no `:` or newline, not `origin-ci` |

An input glob that matches more paths than Origin can list when it prepares
the run fails the run. `inputs: ["**"]` is not listed; it checks out the whole
commit.

## Notes

- Source: https://docs.grok.com/build/agents-window/origin/ci/limits (retrieved 2026-12-23)

## Related

- [origin index](./README.md)
