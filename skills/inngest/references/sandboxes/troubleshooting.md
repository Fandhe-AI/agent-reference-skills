# Sandboxes troubleshooting

Diagnose a failed Sandbox operation and decide whether it is safe to retry.

## Signature / Usage

When a Sandbox operation fails, find its step in the run trace or inspect the direct SDK error. Check the resource’s current state before retrying: a lost response does not prove that a command or mutation failed. Keep the error `code`, `requestId`, and resource ID for investigation.

> **Open beta.** Sandboxes are available on Pro plans and above. The guidance below describes the `inngest@4.21.1+` beta; selecting an image and Sandbox tools need `inngest@4.25.0+`. The API and limits can change.

Snippet taken from https://www.inngest.com/docs-markdown/sandboxes/best-practices, applied to the readiness failure described under "Create returns an ID but the Sandbox is not ready": keep the ID with `runningTimeout: false`, wait separately, and destroy in `finally`.

```typescript
const sandbox = await inngest.sandboxes.create({
  name: `job-${jobId}`,
  vcpu: 1,
  memoryMb: 1024,
  runningTimeout: false, // get the ID before the readiness wait
});

try {
  await sandbox.waitUntilRunning();
} finally {
  await sandbox.destroy();
}
```

### Before you retry

1. **Find the operation.** Record whether the call used `step.sandbox`, `inngest.sandboxes`, or REST. For an SDK error, read `SandboxError.action`, `code`, `ambiguous`, `retryable`, `requestId`, and any Sandbox, process, or snapshot ID. Branch on the code, not the message. A `SandboxValidationError` has no `code`: the SDK rejected the options before sending the request, or could not read the response. Fix the call rather than retrying it.
2. **Check current state.** Get the Sandbox, process, or snapshot with its ID. SDK objects are views of an earlier response; a fresh Get shows the current state. A missing resource can also mean it belongs to another workspace or environment.
3. **Check the effect.** A failed response can follow a successful command or mutation. Inspect an external result or application completion marker before repeating work that changes state.
4. **Preserve evidence.** Keep the run ID, step ID, error code, request ID, resource IDs, and the time of the attempt when you contact Inngest.

### Create returns `403 access_denied`

**Check:** Confirm that the account is on Pro or above, that the call targets the intended Inngest Cloud environment, and that server-side code uses that environment’s `INNGEST_SIGNING_KEY`. Keep the key out of browser code.

**Fix:** If the account is on a plan below Pro, [upgrade your plan](https://app.inngest.com/billing/plans), then retry Create. Changing the Sandbox name or size does not grant access. Resume and snapshot Create check access the same way.

### Too many Sandboxes are active

**Check:** Create or Resume returns `429 sandbox_concurrency_limit_exceeded` when the account reaches its plan's limit on active Sandboxes. Starting, running, pausing, resuming, and terminating Sandboxes count; `PAUSED` Sandboxes do not. Unfinished custom image builds also count.

**Fix:** Destroy Sandboxes you no longer need, or pause ones you will come back to, then retry. If you need more concurrent Sandboxes, contact Inngest.

### Create rejects a size or cannot place the Sandbox

**Check:** A fresh beta Sandbox accepts 1, 2, 4, 8, or 16 vCPU with 1, 2, or 4 GiB of memory per vCPU (for example `2 / 2048`, `2 / 4096`, or `2 / 8192`). Other sizes return `400 invalid_field_format`. A supported size can still fail when no matching capacity is available. That returns `503 compute_unavailable`, the same code as any other temporary compute or storage availability failure.

**Fix:** Correct an unsupported size. For `compute_unavailable`, retry later or use another supported size. If Create returned an unconfirmed availability failure, reuse the **same active name and configuration** rather than making a second named Sandbox. Do not claim a placement time from the SDK’s readiness wait.

### Create returns `409 sandbox_name_taken`

**Check:** Active Sandbox names are unique within a workspace. Create with the same name returns the existing Sandbox only when that Sandbox is still starting or `RUNNING` and the configuration matches: size, image, environment, selected secrets, and source snapshot. A paused, pausing, or resuming Sandbox with that name returns `sandbox_name_taken`. Image references are compared as written, so `my-image` and `my-image:latest` do not match.

**Fix:** Get or list the existing Sandbox and use it, Resume it if it is paused, or Destroy it before reusing the name. To start a separate Sandbox, use a different name.

### A custom-image Sandbox stops right after it starts

**Check:** If the image sets `ENTRYPOINT` or `CMD`, that command owns the Sandbox's lifetime, as with `docker run`. When it exits with status 0, the Sandbox becomes `TERMINATED`. When it exits with a nonzero status, the Sandbox becomes `FAILED` and its error reports the exit status. Many base images, such as `alpine`, default to a shell that exits immediately.

**Fix:** Give the image a long-running command, such as your server or `CMD ["tail", "-f", "/dev/null"]`, then publish a new tag and create a new Sandbox. See [how the image's command runs](https://www.inngest.com/docs-markdown/sandboxes/features/custom-images#how-the-image-s-command-runs).

### Create rejects selected secrets

**Check:** Create selects active workspace secrets by exact, case-sensitive name. Names must be unique, valid environment keys, and different from keys in the literal `environment` object. The caller must use the workspace that owns those secrets. Each of these problems, and a secret that is missing or archived, returns `400 invalid_field_format`.

**Fix:** Correct the names or key overlap and retry Create with the intended configuration. A clone cannot select new secrets; it carries values captured in the source snapshot. Pause and Resume do not fetch rotated values again.

### Create rejects the image

**Check:** `404 sandbox_image_not_found` means the image is not published to this workspace. `409 sandbox_image_not_ready` means it exists but its build or upload has not finished. A reference is a name, `name:tag`, or `name@sha256:<hex>`. A name without a tag uses `latest`. A snapshot clone cannot select an image.

**Fix:** Correct the reference, publish the image first, or wait for its build to finish and retry. See [Choose an image](https://www.inngest.com/docs-markdown/sandboxes/features/base-images#choose-an-image).

### Code in the Sandbox gets a `ToolError`

**Check:** The tool name must be an own key of `tools`. A `tool.step()` with an `input` schema rejects arguments that do not match it before anything runs, and a tool that still fails after its retries raises the error. Also check that the call used named arguments for a `tool.step()` with an `input` schema and positional ones for a plain function.

**Fix:** Catch `ToolError` in the Sandbox code, or fix the arguments or the tool. The failed attempt is a step in the run trace. See [Tools](https://www.inngest.com/docs-markdown/sandboxes/features/tools).

### Create returns an ID but the Sandbox is not ready

**Check:** A TypeScript Create waits up to 120 seconds for `RUNNING` by default. When that wait ends, the SDK throws `sandbox_start_timed_out`; it does not cancel Create or destroy the Sandbox. If the Sandbox reaches `FAILED` or a terminal state instead, the SDK throws `sandbox_start_failed`. Get the Sandbox by ID and inspect `PENDING`, `STARTING`, `RUNNING`, `FAILED`, or `TERMINATED`.

**Fix:** If it is still starting, wait for `RUNNING` before running commands. If it failed, inspect the resource error and clean up the Sandbox. When cleanup after readiness failure matters, create with `runningTimeout: false` so you retain the ID, then call `waitUntilRunning` separately. Do not issue an unrelated new Create while the first Sandbox may still be starting.

### A command failed, timed out, or lost output

**Check:** Through the direct client (`inngest.sandboxes`) and REST, a nonzero `exitCode` is a command result, not an SDK exception. In `step.sandbox`, `sh`, `python`, `typescript`, and `$` fail the step on a nonzero exit by default; allow codes with `exitCodes` or read the failure with `getCommandError` (see [Exit codes and errors](./exit-codes.md)). Read `stdout`, `stderr`, and `exitCode`. Through the direct client and REST, a captured command has a 30-second default observation timeout and a five-minute maximum; in `step.sandbox`, see [Long-running commands](https://www.inngest.com/docs-markdown/sandboxes/features/commands#long-running-commands). `sandbox_exec_timed_out`, `sandbox_exec_output_too_large`, or `operation_ambiguous` can arrive after the command ran.

**Fix:** Correct the command when its exit code shows an application error. For a timeout or unconfirmed result, inspect the command’s external effects or an application-defined completion marker before running it again. Use a managed process for work that must run longer than a captured command. If output is too large, write it to a file or external store and return a small summary. The direct client and REST cap captured output at 4 MiB; `step.sandbox` retains a 2 MiB tail and reports `result.output.truncated`. A truncated tail does not contain the full output.

### The error is `operation_ambiguous`

**Check:** Read `SandboxError.action`. This code means the operation may have completed without a confirmed result. It is not a Sandbox state.

**Fix by action:**

- `exec`: Inspect the command’s external effect or completion marker. Do not rerun it automatically.
- `process.start`: List processes and compare command and start time. If you cannot identify the process, stop and reconcile manually before starting another.
- `process.signal`: Get or wait for the process. Send another signal only when duplicate delivery is safe.
- `snapshot.create`: List recent snapshots and inspect their status before creating another.

Create, Destroy, Pause, Resume, snapshot Delete, and an identical file upload have repeat-safe behavior after an unconfirmed availability failure under the current beta contract. An unexpected ambiguous `step.sandbox` error is non-retryable; let it surface unless your function implements deliberate reconciliation. The direct client never retries calls automatically.

### A managed process is `LOST` or its output is missing

**Check:** Get the process and Sandbox states. `LOST` can follow Sandbox runtime loss. In the beta, process metadata and retained output live with that runtime and have no recovery path. Also check how you sent a signal: the SDK defaults `includeChildren` to `true`, REST defaults it to `false`, and descendant delivery is reliable only with signal 9 in the current beta. Another descendant signal can make terminal state unobservable. A `sandbox_process_wait_timed_out` response ends the wait, not the process.

**Fix:** Treat a `LOST` process as an unknown outcome. Check external effects before starting replacement work. Pass `includeChildren` explicitly. Use `false` for graceful `SIGTERM`; use signal 9 when you need descendant delivery in the beta. If output returns `sandbox_process_output_not_retained`, it has been evicted: each process keeps about 512 KiB, and only the newest 32 output rings remain. Persist important output before destroying the Sandbox. Live streams are best effort. The SDK does not reconnect a stream; opening it again starts from the retained tail, so it can repeat chunks you already read.

### Pause or Resume did not finish

**Check:** Get the Sandbox again. The TypeScript SDK's `pause()` and `resume()` wait up to five minutes for `PAUSED` or `RUNNING`. If that wait ends first, they throw `sandbox_start_timed_out`, for Pause as well as Resume; if the Sandbox reaches `FAILED` or `TERMINATED`, they throw `invalid_request`. While a pause or resume is in progress, REST reports the Sandbox as `STARTING`. Commands, files, logs, and process operations require `RUNNING`; calling them on a Sandbox in another state returns `409 invalid_request`. A pause is a cold checkpoint and can interrupt external connections.

**Fix:** Wait for `PAUSED` before treating the Sandbox as paused, or for `RUNNING` before using it after Resume. Resume returns the same Sandbox ID, filesystem, and memory. Repeating Pause or Resume after an unconfirmed availability failure continues the state-based transition in the beta. If the Sandbox is `FAILED` or terminal, inspect its error; Resume does not restore a destroyed Sandbox. A paused Sandbox is kept for a limited retention period; after that it becomes `TERMINATED` and cannot resume. A user snapshot does not support in-place restore.

### A snapshot or clone is pending, unavailable, or expired

**Check:** Snapshot Create first returns `CREATING`. The TypeScript SDK waits up to five minutes for `READY`; when that wait ends it throws `sandbox_snapshot_wait_timed_out`, which does not cancel the background upload. `403 sandbox_snapshot_limit_exceeded` means the account reached its snapshot count or storage quota, and `409 sandbox_snapshot_name_taken` means another snapshot already uses that name. Get the snapshot or list recent snapshots before another Create. A clone needs a `READY` snapshot. Check `expiresAt`, status (`CREATING`, `READY`, `DELETING`, `DELETED`, `FAILED`, or `LOST`), and any snapshot error. A snapshot past its `expiresAt` cannot be cloned. `sandbox_snapshot_not_ready` means the requested operation cannot use the current status; `sandbox_snapshot_not_found` can also mean the snapshot is outside the selected workspace.

**Fix:** Wait for `READY` before cloning. For a quota error, delete snapshots you no longer need. If Snapshot Create had an ambiguous result, list recent snapshots and reconcile rather than creating another immediately. If a snapshot is `FAILED`, `LOST`, deleted, or expired, use a valid source Sandbox to make a new one; an expired snapshot is not permanent storage. A clone is a **new** Sandbox with a new ID. A clone that is still `STARTING` follows the Create readiness checks above. Flush application state before taking a new snapshot because beta snapshots are crash-consistent.

### The Sandbox reached its runtime limit

**Check:** Your plan sets how long a Sandbox can run, up to 24 hours. When a Sandbox reaches that limit, Inngest pauses it; it is not destroyed or marked `FAILED`. Commands then fail because the Sandbox is no longer `RUNNING`. Get the Sandbox to check whether it is `PAUSED`. See [Runtime expiry](https://www.inngest.com/docs-markdown/sandboxes/limits#runtime-expiry) for what happens to running commands and processes.

**Fix:** Resume the Sandbox to keep working. Each Resume starts a new runtime window of the full length. Save lasting artifacts outside the Sandbox, because a paused Sandbox is only kept for a limited retention period. A destroyed or terminal Sandbox cannot resume.

### A durable run failed before Destroy

**Check:** Find the Sandbox ID from the successful Create step or from a stable job-derived name. Check whether the Sandbox is still active, already `TERMINATING`, terminal, or missing. A completed `step.sandbox` result is memoized, but that does not preserve the guest process. Whether cleanup happens after a permanent failure depends on who owns the Sandbox: one created with the default owner is destroyed when the run ends (see [Run-owned Sandboxes](./run-owned.md)), while an `owner: "persistent"` Sandbox and direct-client Sandboxes are not.

**Fix:** Destroy a Sandbox that the failed run no longer needs if it is persistent, owned by another run, or created through the direct client. A Sandbox owned by the failed run is destroyed when the run ends. To avoid manual cleanup, scope the Sandbox with `await using` or `group.sandbox()`, or use `step.sandbox.python` or `step.sandbox.typescript`; these destroy it for you. See [Managed lifecycle](https://www.inngest.com/docs-markdown/sandboxes/features/managed-lifecycle#scope-a-sandbox-to-a-block). In the beta low-level API, keep a Destroy step on the successful path and use an Inngest `onFailure` handler or separate cleanup function when permanent failure must release it. Direct client code should normally use `finally`. Cleanup should tolerate an already terminating, terminal, or missing Sandbox. A JavaScript `finally` around durable steps does not guarantee cleanup after permanent failure or cancellation.

### A Sandbox operation does not appear in the trace

**Check:** Confirm that the operation ran inside an Inngest function through `step.sandbox`, that the client has `sandboxMiddleware()`, and that each call uses a stable step ID. Open the run in the same environment where the event was sent. A call through the immediate `inngest.sandboxes` client or REST does not create a durable step in that run.

**Fix:** Use `step.sandbox` for Sandbox operations that belong in a durable function trace. Inspect the function run and its step errors. Use the step ID to locate the operation.

### More help

Use the [Quick start](https://www.inngest.com/docs-markdown/sandboxes/quick-start) to reproduce a Create–command–Destroy run. [Reference](https://www.inngest.com/docs-markdown/sandboxes/reference) lists API calls and errors, [Limits](https://www.inngest.com/docs-markdown/sandboxes/limits) lists beta bounds and their errors, and [Managed lifecycle](https://www.inngest.com/docs-markdown/sandboxes/features/managed-lifecycle) explains durable cleanup and uncertain outcomes.

When reporting an issue, include the SDK or REST surface, operation, stable error code, request ID, run and step IDs when relevant, resource IDs, and whether repeating the operation could duplicate a mutation. A Sandbox is an isolated microVM for code. A [branch deploy](https://www.inngest.com/docs-markdown/platform-and-operations/environments-and-branch-deploys) is a deployment preview for a Git branch.

## Notes

- Open beta: Sandboxes are available on Pro plans and above (see the callout on this page).
- Source inconsistency: this page says a fresh beta Sandbox accepts 1, 2, 4, 8, or 16 vCPU, that a plan sets runtime up to 24 hours, and that each Resume starts a new runtime window of the full length. The Limits page (./limits.md) says 1, 2, or 4 vCPU and one hour of active runtime per Sandbox, and the Reference, Pause and resume, and Managed lifecycle pages say Resume keeps the remaining runtime. The text above is kept verbatim from this page; use the Limits page figures as the beta bounds and check the Sandbox's actual entitlement. The npm `inngest` 4.27.0 SDK validates only that `vcpu` is a positive integer (`components/sandbox/validation.js`), so the allowed sizes are enforced by the service, not the SDK.
- Source: https://www.inngest.com/docs-markdown/sandboxes/troubleshooting (retrieved 2026-12-10)

## Related

- [Limits](./limits.md)
- [Reference](./reference.md)
- [Managed lifecycle](./managed-lifecycle.md)
- [Exit codes and errors](./exit-codes.md)
