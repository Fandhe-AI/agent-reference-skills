---
source: https://docs.grok.com/build/agents-window/origin/ci/results-and-reruns
---

# Results, logs, and reruns

Each job posts a check on the pull request or commit. This page covers how to read a check, find logs, and re-run or cancel a run.

## Signature / Usage

### Reading a job's check

Each job's check is named by its job id. Its title says how the job ended:

| Title                    | Meaning                                                                   |
| ------------------------ | ------------------------------------------------------------------------- |
| `Passed`                 | Every step succeeded.                                                     |
| `Restored from cache`    | An identical job already passed, so this one did not run. There is no log. |
| `Exit code N`            | A step exited with status N.                                              |
| `Failed`                 | The job failed without a failing step, for example when its outputs could not be collected. |
| `Infrastructure failure` | The sandbox failed before the job finished. This is not the job's code.   |
| `Timed out`              | The job ran past its `timeout` or the run's six-hour limit.               |
| `Timed out waiting to run` | The job never started, because its wait for a job slot or machine capacity ran out. The summary says which. |
| `Skipped`                | A job it `needs`, or a job before that one, did not pass, so it never started. |
| `Not selected`           | The run did not select the job, and the job sets [`reportWhenUnselected`](./ci-choosing-jobs.md#required-checks-on-every-pull-request). A required check counts it as passing. |
| `Cancelled`              | The run stopped, a job it `needs` was cancelled, or a person cancelled it (`Cancelled by @handle`). |

A job that is waiting on `needs` shows `Waiting` and names the jobs it waits
for. The check's details list how long each step took and end with the last
48 KiB of the job's log.

A repository runs a limited number of Origin CI jobs at once. The rest wait in
its queue for up to an hour each. When a newer push or pull request head
replaces a run, that run's waiting jobs leave the queue.

The **Origin CI** rollup check lists every job with its outcome. When the run
fails before any job starts, the rollup carries the reason instead. The common
ones are:

- `origin.ci.ts` did not compile. The compiler's message is in the check.
- Compiling the config files took longer than 30 seconds, or one file's evaluation exceeded its 2-second limit.
- The change touched more than 20,000 files.
- The job graph was rejected, for example because more than 256 jobs were
  selected.
- Origin could not list every path a job's inputs match, or could not package
  the job inputs or checkout within their size limits.

### Jobs that don't fail the run

By default, any failing job fails the rollup. Two fields change that:

- `allowFailure: true` keeps the job's failure, timeout, or cancellation out
  of the rollup, and jobs that `need` it still run unless it was cancelled.
- `optional: true` keeps the job out of the rollup whatever its result. Jobs
  that `need` it still wait for it to pass.

To run a job after a failure without hiding the failure, set
[`afterNeeds: "finished"`](./ci-choosing-jobs.md#running-after-a-job-fails) on the
job that should run, not `allowFailure` on the job that fails.

### The CI pages

A check's details link opens its run on cursor.com. A pull request's runs open
in its **Checks** tab. Push runs, and a list of every job in the repository,
are under the repository's **Settings > CI** tab.

- The run page lists each job and its outcome. Its **Timeline** view lays the
  jobs out over time and marks the critical path, the chain of jobs that set
  the run's length.
- The job page's timeline has a lane for each wait and phase of the job, such
  as checkout, the steps, and output collection. Under it is the job's log,
  which you can search and download.

### Logs

Read a finished job's full log on its job page, or with the Origin CLI:

```bash
origin pr checks <number> --log apps/web.test
```

A job's log stops at 64 MiB. Output after that is discarded while the job
keeps running, and the check says so.

When a log says a command was not found, the image does not have it: install
it in an earlier step, or pick an image that has it. When a command cannot find
a file that exists in the repository, the file is probably missing from the
job's `inputs`.

To reproduce a failure, copy only the job's declared inputs into an empty
directory, at the same relative paths, and run the steps there in the job's
image. A command that passes in a full
checkout and fails in that directory reads a file you did not declare.

## Options / Props

### Spans from your own code

Every job runs an OpenTelemetry receiver on loopback,
and each step's environment points OTLP exporters at it:

- `OTEL_EXPORTER_OTLP_ENDPOINT=http://127.0.0.1:4318` and
  `OTEL_EXPORTER_OTLP_PROTOCOL=http/protobuf`, so an SDK's OTLP HTTP exporter
  needs no endpoint in code. The receiver also takes OTLP/JSON.
- `TRACEPARENT`, the W3C trace context of the running step. Extract it as
  the parent of your first span to nest your spans under that step.

When the job finishes, the job page's timeline shows the spans under their
step. Flush the exporter before the step exits, or its last spans are lost. A
job whose `env` sets its own OTLP endpoint or protocol, `OTEL_TRACES_EXPORTER`,
`OTEL_CONFIG_FILE`, or `OTEL_SDK_DISABLED` keeps its own exporter and gets no
receiver. A job restored from the cache has no spans.

A minimal Node step:

```javascriptWithoutSDK
import { ROOT_CONTEXT, defaultTextMapGetter } from "@opentelemetry/api";
import { W3CTraceContextPropagator } from "@opentelemetry/core";
import { OTLPTraceExporter } from "@opentelemetry/exporter-trace-otlp-proto";
import { BasicTracerProvider, BatchSpanProcessor } from "@opentelemetry/sdk-trace-base";

const provider = new BasicTracerProvider({
  spanProcessors: [new BatchSpanProcessor(new OTLPTraceExporter())],
});
const step = new W3CTraceContextPropagator().extract(
  ROOT_CONTEXT,
  { traceparent: process.env.TRACEPARENT, tracestate: process.env.TRACESTATE },
  defaultTextMapGetter,
);

const span = provider.getTracer("build").startSpan("build report", {}, step);
// ... the step's work ...
span.end();
await provider.shutdown();
```

### Re-running

Open the pull request's **Checks** tab and use **Re-run** on a finished Origin
CI check. Origin starts a new run of the pull request's current head. For a
push check, the new run tests the same commit. A check can be re-run only
once, and only after it finishes; to go again, re-run a check from the new
run. Jobs whose cached result still applies are restored from the cache
instead of running again.

### Cancelling

Anyone with write access to the repository can cancel from the CI pages.
**Cancel run** on the run page stops its queued and running jobs. **Cancel**
on a job stops that job and every unfinished job that waits on it, and the
confirmation names those jobs first. A job that waits on a cancelled job is
cancelled even when the cancelled job sets `allowFailure`. A job that finishes
before the cancel lands keeps its result. The jobs a cancelled run stopped,
and a job you cancelled, read `Cancelled by @handle`.

A run also stops on its own when:

- a new commit is pushed to the pull request, or it gets a new base, and a
  new run replaces it ([what starts a run](./ci.md#how-a-run-works));
- the pull request is closed or merged;
- for a push run, a newer push to the same branch starts, unless the root
  config's [`concurrency`](./ci-choosing-jobs.md#run-concurrency) says otherwise.

Jobs still running when the run stops report `Cancelled`.

## Notes

- Source: https://docs.grok.com/build/agents-window/origin/ci/results-and-reruns (retrieved 2026-12-23)

## Related

- [origin index](./README.md)
