---
source: https://docs.grok.com/build/agents-window/origin/ci/caching-and-outputs
---

# Caching, outputs, and other features

This page covers how Origin CI reuses results and passes files between jobs, plus Cloud Agent environments, builtin steps, shared helpers, and the language version.

## Signature / Usage

### Action caching

When a job passes, Origin CI can store the result under a key built from
everything the job could depend on: the content of its inputs, its steps, its
`env`, its image digest, its platform, its allowed hosts, the outputs it
takes from other jobs, and the commit when its checkout has `.git` (see
[The checkout](./ci-job-environment.md#the-checkout)). A job that should hit across
commits sets `checkout: { git: false }`. A later job with the same key, in any pull request or
push of the same repository, is restored instead of run. Its check reads
`Restored from cache`, and it has no log.

A job can be served from the cache only when all of these hold:

- it declares `inputs`;
- it does not set `alwaysRun: true`;
- its network is closed with `egress: { allow: [] }`, or its allow list is
  marked `reproducible: true`;
- it sets no `egress.tcp` and no `oidc`, and is not `kind: "deploy"`;
- it boots from an image, not a Cloud Agent environment.

`reproducible: true` is your promise that whatever the job fetches from its
allowed hosts is pinned by its inputs, such as a lockfile. Origin does not
check what those hosts serve; the host names become part of the key. It
requires block mode:

```typescript
egress: { allow: ["registry.npmjs.org"], reproducible: true },
```

Runs on a protected branch, meaning the default branch or one a ruleset blocks
direct updates to, don't take that promise from a pull request. They restore
a `reproducible` job only from an earlier protected-branch run, so a push to
`main` runs the job again even when a pull request already cached the same
key.

Only successful runs are stored, and nothing is stored when the repository's
privacy mode does not allow storage. Image tags are pinned before the key is
computed, so a tag that moves to a new image misses the cache.

In this pair, `lint` declares its inputs and closes the network, so it is
cacheable. `greet` closes the network but declares no inputs, so it runs every
time:

```typescript
lint: {
  // Tight inputs and no .git: an edit outside src/ must not miss the cache.
  inputs: ["src/**", "package.json"],
  egress: { allow: [] },
  checkout: { git: false },
  steps: ["node --check src/index.js"],
},
greet: {
  image: "node:22",
  egress: { allow: [] },
  steps: ["node scripts/greet.js"],
},
```

`inputs: []` declares that a job reads no files. It starts in an empty
workspace, and like any job with declared inputs and a closed network, it is
cacheable.

## Options / Props

### Outputs between jobs

A job lists the files it produces in `outputs`, as globs relative to its
config's directory. Another job takes them by naming the producer in its
`inputs`. That also makes it wait for the producer, so it needs no separate
`needs` entry.

`job()` from `@origin/ci` returns a handle whose `outputs()` names the
producer. Here the consumer takes one named output set:

```typescript
const cache = job({
  id: "sdk-outputs",
  inputs: ["go.mod"],
  outputs: { cache: [".gomodcache/**"] },
  steps: ["echo sdk-outputs"],
});
const jobs: Job[] = [
  cache,
  job({
    id: "sdk-inputs",
    inputs: [cache.outputs("cache")],
    steps: ["echo sdk-inputs"],
  }),
];
```

The forms are interchangeable:

- `outputs: ["dist/**"]` is one unnamed set. `outputs: { name: [...] }`
  declares named sets.
- `inputs: [{ from: "build" }]` takes every output of `build`, and
  `{ from: "build", output: "name" }` takes one named set. In a record of
  jobs, `job("build").outputs("name")` builds the same reference.

The consumer sees the producer's files at their repository paths. Its cache
key includes the digest of those files, so it re-runs only when what it
consumes changed. If a declared output path is missing when the consumer
starts, the consumer fails during setup.

Outputs may not be the whole workspace, and a glob may not end in `/`. One
job's outputs are limited to 64,000 files, 64 MiB per file, and 1 GiB in
total.

### Cloud Agent environments

`agentEnvironment` boots a job from a Cloud Agent environment's latest
successful snapshot instead of an image. Name the environment or give its
public id. The environment must belong to the repository's owner, and its
saved repositories must be exactly this repository. It is mutually exclusive
with `image`, can be set as a default on a root or nested config, and makes the
job ineligible for the action cache.

### Builtin steps

`@origin/ci` exports step helpers for common toolchains, such as
`pnpmInstall()`, `pnpmTest()`, `npmCi()`, `cargoTest()`, `goTest()`, `pytest()`,
and `ruff()`. Each runs one command and declares the files it reads as inputs,
relative to the config's directory:

```typescript
{ id: "node-steps", steps: [pnpmInstall(), pnpmTest(), pnpmLint(), pnpmTypecheck()] },
```

The job helpers for Docker, AWS, GCP, Slack, Codecov, and Playwright, such as
`dockerBuildJob()` and `slackNotifyJob()`, request the `docker` capability or
a secret. A Docker job's image needs its own daemon; see
[Docker](./ci-limits.md#docker).

### Sharing code between configs

An `origin.ci.ts` can import helpers by relative path. `import { base } from
"./shared"` loads `shared.ci.ts`, `shared.js`, or `shared/index.ci.ts`. One
`origin.ci.ts` cannot import another.

### Language version

A config can pin the version of the `origin.ci.ts` language with
`version: "YYYYMMDD"`. Omitted, it uses the compiler's default, which is what
a new config should do.

## Notes

- Source: https://docs.grok.com/build/agents-window/origin/ci/caching-and-outputs (retrieved 2026-12-23)

## Related

- [origin index](./README.md)
