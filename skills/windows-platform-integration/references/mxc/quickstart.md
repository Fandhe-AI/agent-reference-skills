# Quickstart: run a workload with the MXC SDK

Run a command in Windows process isolation with a read-only input, a writable output folder, and denied network and UI access, then verify a denied operation.

## Signature / Usage

Create a project.

.NET:

```powershell
dotnet new console -n MxcQuickstart
Set-Location MxcQuickstart
dotnet add package Microsoft.Mxc.Sdk
```

TypeScript:

```powershell
New-Item -ItemType Directory MxcQuickstart
Set-Location MxcQuickstart
npm init -y
npm pkg set type=module
npm install @microsoft/mxc-sdk
npm install --save-dev tsx
```

Rust:

```powershell
cargo new mxc-quickstart
Set-Location mxc-quickstart
cargo add mxc-sdk
```

.NET (`Program.cs`, run with `dotnet run`):

```csharp
using Microsoft.Mxc.Sdk.V1;

if (!OperatingSystem.IsWindows())
{
    Console.Error.WriteLine("This example requires Windows.");
    return 1;
}

try
{
    var support = MxcPlatform.GetPlatformSupport();
    if (!support.IsSupported ||
        !support.AvailableMethods.Contains(ContainmentBackend.ProcessContainer))
    {
        Console.Error.WriteLine(support.Reason ?? "Windows ProcessContainer is unavailable.");
        return 1;
    }

    string inputDirectory = Path.GetFullPath(@"workspace\input");
    string outputDirectory = Path.GetFullPath(@"workspace\output");
    string outputFile = Path.Combine(outputDirectory, "result.txt");
    string commandInterpreter = Path.Combine(Environment.SystemDirectory, "cmd.exe");

    Directory.CreateDirectory(inputDirectory);
    Directory.CreateDirectory(outputDirectory);
    File.WriteAllText(Path.Combine(inputDirectory, "input.txt"), "Hello from MXC!\n");

    var request = new ContainerRequest(
        $"\"{commandInterpreter}\" /d /c type input.txt > \"{outputFile}\"")
    {
        Containment = new Containment.Process(),
        Filesystem = new FilesystemPolicy
        {
            ReadonlyPaths = { inputDirectory, commandInterpreter },
            ReadwritePaths = { outputDirectory },
        },
        // Omitted network and UI permissions remain denied.
        WorkingDirectory = inputDirectory,
        Environment = new()
        {
            ["SystemRoot"] = Environment.GetFolderPath(Environment.SpecialFolder.Windows),
            ["LOCALAPPDATA"] = outputDirectory,
            ["TEMP"] = outputDirectory,
            ["TMP"] = outputDirectory,
        },
        TimeoutMs = 30_000,
    };

    ExecutionResult result = await MxcContainer.RunAsync(request);
    Console.Write(result.Stdout);
    Console.Error.Write(result.Stderr);
    foreach (string warning in result.Warnings)
    {
        Console.Error.WriteLine(warning);
    }

    if (result.TimedOut)
    {
        Console.Error.WriteLine("The workload exceeded its timeout.");
        return 1;
    }

    Console.WriteLine($"Sandbox exited with code {result.ExitCode}");
    if (result.ExitCode == 0)
    {
        Console.Write(File.ReadAllText(outputFile));
    }
    return result.ExitCode;
}
catch (MxcException ex)
{
    Console.Error.WriteLine(ex);
    if (ex.Remediation is not null)
    {
        Console.Error.WriteLine(ex.Remediation);
    }
    return 1;
}
```

TypeScript (`sandbox.ts`, run with `npx tsx sandbox.ts`):

```typescript
import {
  getPlatformSupport,
  MxcError,
  run,
  type ContainerRequest,
} from '@microsoft/mxc-sdk/v1';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join, resolve } from 'node:path';

try {
  const systemRoot = process.env.SystemRoot;
  if (process.platform !== 'win32' || !systemRoot) {
    throw new Error('This example requires Windows and SystemRoot.');
  }

  const support = getPlatformSupport();
  if (!support.isSupported || !support.availableMethods.includes('processcontainer')) {
    throw new Error(support.reason ?? 'Windows ProcessContainer is unavailable.');
  }
  for (const warning of support.isolationWarnings ?? []) {
    console.error(warning);
  }

  const inputDirectory = resolve('workspace', 'input');
  const outputDirectory = resolve('workspace', 'output');
  const outputFile = join(outputDirectory, 'result.txt');
  const commandInterpreter = join(systemRoot, 'System32', 'cmd.exe');

  mkdirSync(inputDirectory, { recursive: true });
  mkdirSync(outputDirectory, { recursive: true });
  writeFileSync(join(inputDirectory, 'input.txt'), 'Hello from MXC!\n');

  const request: ContainerRequest = {
    command: `"${commandInterpreter}" /d /c type input.txt > "${outputFile}"`,
    containment: { type: 'process' },
    filesystem: {
      readonlyPaths: [inputDirectory, commandInterpreter],
      readwritePaths: [outputDirectory],
    },
    // Omitted network and UI permissions remain denied.
    workingDirectory: inputDirectory,
    environment: {
      SystemRoot: systemRoot,
      LOCALAPPDATA: outputDirectory,
      TEMP: outputDirectory,
      TMP: outputDirectory,
    },
    timeoutMs: 30_000,
  };

  const result = await run(request);
  process.stdout.write(result.stdout);
  process.stderr.write(result.stderr);
  for (const warning of result.warnings) {
    console.error(warning);
  }

  if (result.timedOut) {
    throw new Error('The workload exceeded its timeout.');
  }

  console.log(`Sandbox exited with code ${result.exitCode}`);
  if (result.exitCode === 0) {
    process.stdout.write(readFileSync(outputFile, 'utf8'));
  }
  process.exitCode = result.exitCode;
} catch (error) {
  console.error(error);
  if (error instanceof MxcError && error.remediation) {
    console.error(error.remediation);
  }
  process.exitCode = 1;
}
```

Rust (`src\main.rs`, run with `cargo run`):

```rust
use std::env;
use std::error::Error;
use std::fs;
use std::io::{self, Write};
use std::path::Path;

use mxc_sdk::v1::{self, ContainerRequest, Containment, FilesystemPolicy, WaitResult};

fn main() {
    match run() {
        Ok(code) => std::process::exit(code),
        Err(error) => {
            eprintln!("{error}");
            std::process::exit(1);
        }
    }
}

fn run() -> Result<i32, Box<dyn Error>> {
    if !cfg!(windows) {
        return Err("This example requires Windows.".into());
    }

    let support = v1::platform_support();
    if !support.is_supported
        || !support.available_methods.iter().any(|method| method == "processcontainer")
    {
        let reason = support
            .reason
            .unwrap_or_else(|| "Windows ProcessContainer is unavailable.".into());
        return Err(reason.into());
    }

    let system_root = env::var("SystemRoot")?;
    let project_directory = env::current_dir()?;
    let input_directory = project_directory.join("workspace").join("input");
    let output_directory = project_directory.join("workspace").join("output");
    let output_file = output_directory.join("result.txt");
    let command_interpreter = Path::new(&system_root).join("System32").join("cmd.exe");

    fs::create_dir_all(&input_directory)?;
    fs::create_dir_all(&output_directory)?;
    fs::write(input_directory.join("input.txt"), "Hello from MXC!\n")?;

    let input_path = input_directory.display().to_string();
    let output_path = output_directory.display().to_string();
    let request = ContainerRequest {
        containment: Containment::Process,
        filesystem: Some(FilesystemPolicy {
            readonly_paths: vec![input_path.clone(), command_interpreter.display().to_string()],
            readwrite_paths: vec![output_path.clone()],
            ..Default::default()
        }),
        // Omitted network and UI permissions remain denied.
        working_directory: Some(input_path),
        environment: Some(vec![
            ("SystemRoot".into(), system_root),
            ("LOCALAPPDATA".into(), output_path.clone()),
            ("TEMP".into(), output_path.clone()),
            ("TMP".into(), output_path),
        ]),
        timeout_ms: Some(30_000),
        ..ContainerRequest::new(format!(
            "\"{}\" /d /c type input.txt > \"{}\"",
            command_interpreter.display(),
            output_file.display()
        ))
    };

    let result = match v1::run(request, Default::default()) {
        Ok(result) => result,
        Err(error) => {
            eprintln!("{error}");
            if let Some(remediation) = &error.remediation {
                eprintln!("{remediation}");
            }
            return Ok(1);
        }
    };
    io::stdout().write_all(&result.stdout)?;
    io::stderr().write_all(&result.stderr)?;
    for warning in &result.warnings {
        eprintln!("{warning}");
    }

    let exit_code = match result.outcome {
        WaitResult::Exited(code) => code,
        WaitResult::TimedOut => return Err("The workload exceeded its timeout.".into()),
    };

    println!("Sandbox exited with code {exit_code}");
    if exit_code == 0 {
        print!("{}", fs::read_to_string(&output_file)?);
    }
    Ok(exit_code)
}
```

Each version prints:

```console
Sandbox exited with code 0
Hello from MXC!
```

Verify a denied operation by changing only the output file declaration, so the command writes into the read-only input directory:

.NET:

```csharp
string outputFile = Path.Combine(inputDirectory, "blocked.txt");
```

TypeScript:

```typescript
const outputFile = join(inputDirectory, 'blocked.txt');
```

Rust:

```rust
let output_file = input_directory.join("blocked.txt");
```

## Options / Props

| Prerequisite | Requirement |
| --- | --- |
| OS | Windows 11, version 24H2 or later, with a supported ProcessContainer environment |
| C# | .NET 8 SDK or later, `Microsoft.Mxc.Sdk` NuGet package |
| TypeScript | npm, `@microsoft/mxc-sdk`, Node.js 24.21.0 or later in the 24 line, or 26.8.0 or later |
| Rust | Stable toolchain with the MSVC build tools, `mxc-sdk` crate |
| Shell | A writable working directory and PowerShell for the setup commands |

## Notes

- Expect an access-denied error and a nonzero exit code, with no new `workspace\input\blocked.txt`. Restore the original declaration and confirm the permitted operation still succeeds.
- The host supplies a small, explicit environment instead of inheriting its own variables. For a Windows ProcessContainer workload, include both `SystemRoot` and `LOCALAPPDATA`, or MXC rejects the request before launch. The example points `LOCALAPPDATA`, `TEMP`, and `TMP` at the granted output directory.
- Omitted network and UI permissions remain denied. A supported Windows version doesn't guarantee that every optional feature is available; check [platform support](./platform-support.md). The repository's [OS-version support reference](https://github.com/microsoft/mxc/blob/main/docs/backends/process-container/os-version-support.md) also sets a minimum build revision (at v1.3.0, 26100.9278 for process isolation on 24H2).
- If the permitted run fails, distinguish host setup or configuration errors from a resource denial with [Learning Mode](./learning-mode.md); don't broaden the policy automatically.
- The Learn page says that on some hosts process isolation runs in an AppContainer-based fallback tier needing one-time preparation with `wxc-host-prep.exe` (administrator approval; the host probe or `wxc-exec.exe --probe` names the subcommand). The [v1.1.0 release notes](https://github.com/microsoft/mxc/releases/tag/v1.1.0) say the legacy filesystem-broker and host-permission fallbacks were removed and that unsupported hosts or policies are rejected before workload launch, so check the release you install.
- Adapting the example: replace the command and inputs with a trusted representative workload, review required tools and temporary files, add network or UI access only when needed, and test permitted and denied operations on every target host.
- When a coding agent helps, trusted host code or a person must approve changes to the workload's authority.
- Source: https://learn.microsoft.com/en-us/windows/apps/develop/mxc/quickstart (ms.date 2026-10-27, retrieved 2026-12-26)

## Related

- [Author and validate a policy](./policy.md)
- [Policy examples](./examples.md)
- [Learning Mode](./learning-mode.md)
