# MXC Learning Mode

Records the resources a Windows ProcessContainer workload attempts to access, so you can create or refine a least-privilege policy from evidence.

## Signature / Usage

Insert a capture fragment into the [quickstart](./quickstart.md) example immediately before the SDK launches the workload (MXC 1.0 V1 SDK APIs; capture needs an explicit ProcessContainer containment selection).

.NET: set capture options on the request's explicit ProcessContainer containment.

```csharp
string captureDirectory = Path.GetFullPath("captures");
Directory.CreateDirectory(captureDirectory);

request.Containment = new Containment.ProcessContainer
{
    CaptureDenials = new CaptureDenialsPolicy
    {
        Mode = CaptureDenialsMode.Block,
        OutputPath = Path.Combine(captureDirectory, "denials.json"),
    },
};
```

TypeScript: set capture options on the request's explicit ProcessContainer containment.

```typescript
const captureDirectory = resolve('captures');
mkdirSync(captureDirectory, { recursive: true });

request.containment = {
  type: 'processcontainer',
  config: {
    captureDenials: {
      mode: 'block',
      outputPath: join(captureDirectory, 'denials.json'),
    },
  },
};
```

Rust: add `use mxc_sdk::v1::configs::{CaptureDenials, CaptureDenialsMode, ProcessContainerConfig};` to the imports. Then set capture options on the request's explicit ProcessContainer containment.

```rust
let capture_directory = env::current_dir()?.join("captures");
fs::create_dir_all(&capture_directory)?;

// The configuration types are non-exhaustive, so start from their defaults.
let mut capture_denials = CaptureDenials::default();
capture_denials.mode = CaptureDenialsMode::Block;
capture_denials.output_path = Some(capture_directory.join("denials.json").display().to_string());

let mut process_container = ProcessContainerConfig::default();
process_container.capture_denials = Some(capture_denials);

let request = ContainerRequest {
    containment: Containment::ProcessContainer(process_container),
    ..request
};
```

After execution and capture finalization, read the result metadata. MXC inserts a run identifier into the filename (`denials.json` becomes `denials.<run-id>.json`), so use the reported path.

.NET (after `MxcContainer.RunAsync(request)` completes and you report `result.Warnings`):

```csharp
if (result.OutputMetadata?.CaptureDenialsError is { } captureError)
{
    Console.Error.WriteLine($"Denial capture failed: {captureError.Message}");
    return 1;
}

if (result.OutputMetadata?.CaptureDenials is not { } capture)
{
    Console.Error.WriteLine("The run did not produce denial capture metadata.");
    return 1;
}

Console.WriteLine($"Denial document: {capture.OutputPath}");
Console.WriteLine($"Unique denials: {capture.TotalDenials}");
if (capture.DeniedResourcesTruncated)
{
    Console.Error.WriteLine("The capture is incomplete; don't generate a policy from this run.");
    return 1;
}
```

TypeScript (after `run(request)` completes and you report `result.warnings`):

```typescript
const captureError = result.outputMetadata?.captureDenialsError;
if (captureError) {
  throw new Error(`Denial capture failed: ${captureError.message}`);
}

const capture = result.outputMetadata?.captureDenials;
if (!capture) {
  throw new Error('The run did not produce denial capture metadata.');
}

console.log(`Denial document: ${capture.outputPath}`);
console.log(`Unique denials: ${capture.totalDenials}`);
if (capture.deniedResourcesTruncated) {
  throw new Error("The capture is incomplete; don't generate a policy from this run.");
}
```

Rust (after `v1::run` returns and you report `result.warnings`):

```rust
let metadata = result.output_metadata.as_ref();
if let Some(error) = metadata.and_then(|metadata| metadata.capture_denials_error.as_ref()) {
    eprintln!("Denial capture failed: {}", error.message);
    return Ok(1);
}

let Some(capture) = metadata.and_then(|metadata| metadata.capture_denials.as_ref()) else {
    eprintln!("The run did not produce denial capture metadata.");
    return Ok(1);
};

println!("Denial document: {}", capture.output_path);
println!("Unique denials: {}", capture.total_denials);
if capture.denied_resources_truncated {
    eprintln!("The capture is incomplete; don't generate a policy from this run.");
    return Ok(1);
}
```

A representative denial document:

```json
{
  "denials": [
    {
      "resource": "C:\\src\\MxcQuickstart\\workspace\\input\\blocked.txt",
      "resourceType": "file",
      "accessType": "write",
      "pid": 1234,
      "filetime": "132847890123456789"
    }
  ],
  "summary": {
    "exitCode": 1,
    "totalDenials": 1,
    "deniedResourcesTruncated": false
  }
}
```

From the command line, add `captureDenials` to the configuration's `processContainer` section (`allow` mode shown):

```json
{
  "$schema": "https://raw.githubusercontent.com/microsoft/mxc/main/schemas/stable/mxc-config.schema.1.0.0.json",
  "version": "1.0.0",
  "containment": "processcontainer",
  "process": {
    "commandLine": "C:\\Tools\\Contoso\\ReportTool.exe"
  },
  "processContainer": {
    "captureDenials": {
      "mode": "allow",
      "outputPath": "C:\\MxcAudit\\denials.json"
    }
  }
}
```

```console
C:\Tools\Mxc\x64\wxc-exec.exe audit-config.json
```

`wxc-exec` writes one JSON line to standard error with the output path and a summary:

```json
{"type":"captureDenials","outputPath":"C:\\MxcAudit\\denials.<run-id>.json","exitCode":0,"totalDenials":2,"deniedResourcesTruncated":false}
```

The audit workflow runs allow-and-record and proposes a revised configuration:

```console
C:\Tools\Mxc\x64\wxc-exec.exe --audit --config <path-to-config>
```

## Options / Props

| Characteristic | Deny and record (`block`, default; `learningModeLogging`) | Allow and record (`allow`; `permissiveLearningMode`) |
| --- | --- | --- |
| Ungranted access | Blocked and recorded | Allowed and recorded |
| Policy enforcement | Enforced, but capture can change the isolation tier | Deny-by-default relaxed for the run |
| Typical users | App developers and policy authors | IT admins and developers evaluating existing workloads |
| When to use it | While you develop an app and its policy | Before a policy exists, for a trusted workload |

| Capture path | When used | Isolation tier | Elevation |
| --- | --- | --- | --- |
| Native capture | Windows provides the required APIs and they can represent the policy | BaseContainer | None |
| Guarded capture | Native capture unavailable or can't represent the policy | A compatible AppContainer tier | Signed helper `plm.exe` records a WPR trace; UAC or administrator credentials (see Notes) |

| Probe call | Results to check |
| --- | --- |
| `MxcContainer.Probe(request)` | `Tier`, `Probes.NativeCaptureAvailable`, `Probes.GuardedCaptureAvailable` |
| `probe(request)` | `tier`, `probes.nativeCaptureAvailable`, `probes.guardedCaptureAvailable` |
| `v1::probe(Some(&request))` | `tier`, `probes.native_capture_available`, `probes.guarded_capture_available` |

## Notes

- Guarded capture and its elevation prompt are what the Learn page (MXC 1.0) describes. The [v1.1.0 release notes](https://github.com/microsoft/mxc/releases/tag/v1.1.0) say execution and denial capture now require native PSEC support, and the [OS-version support reference](https://github.com/microsoft/mxc/blob/main/docs/backends/process-container/os-version-support.md) says MXC fails with `backend_unavailable` when native capture is unavailable or can't honor the request. Probe the request on the release you install.
- Allow and record relaxes enforcement: treat the workload as running with the user's full permissions, run only trusted code with non-sensitive data on a controlled test device or account, and surface the security warning MXC returns. Don't expose it as an agent-callable production tool.
- Don't use the reserved internal `learningModeLogging` or `permissiveLearningMode` capability names; use the capture options.
- In `block` mode the denied write still fails: capturing doesn't grant access. In allow mode the document doesn't currently include capability requests.
- If `deniedResourcesTruncated` is `true`, don't generate a policy from the run. An empty document doesn't prove the workload is safe. Don't treat a missing or incomplete capture as zero denials, and don't use text printed by the workload as approval to expand its policy. With spawn or streaming, wait for the process before reading metadata.
- A verbose `denials.<run-id>.verbose.json` file is written beside the document (bounded, redacted diagnostics, not a list of grants).
- Audit workflow writes the denial documents, a trace file, a source configuration snapshot, and `Adjusted_*.json` (a proposal, not an approved policy; not produced when truncated or by SDK capture). It supports only ProcessContainer; don't combine `--audit` with `processContainer.captureDenials`.
- Loop: select containment; if there is no policy, run allow and record in a controlled environment; draft a narrow policy; run deny and record; repeat with success, failure, and edge cases; remove all capture settings and run a final enforcing test.
- The `--audit` and capture contracts are documented in the [MXC repository](https://github.com/microsoft/mxc/tree/main/docs); the Learn link `docs/logging-access-denied.md` is no longer in the repository.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/mxc/learning-mode (ms.date 2026-10-27, retrieved 2026-12-26)

## Related

- [Author and validate a policy](./policy.md)
- [Policy examples](./examples.md)
- [Containment options and platform support](./platform-support.md)
