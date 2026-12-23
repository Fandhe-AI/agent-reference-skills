# winml cgc (experimental)

Lists the D3D12 adapters on the machine and the MLIR patterns an adapter's driver declares it can match. Useful before relying on the CGC path and after a driver update. It queries public Windows APIs and does not compile a model.

## Signature / Usage

```bash
$ winml cgc adapters [options]           # which adapters are here
$ winml cgc patterns [options]           # what a driver declares it can match
```

List adapters with an explicit redist:

```console
$ winml cgc adapters --d3d12-dir C:\path\to\D3D12
redist: C:\path\to\D3D12 (SDK 720, x64)
IDX ADAPTER                        DRIVER            TYPE       ATTRIBUTES  MLIR
--------------------------------------------------------------------------------
0   NVIDIA GeForce RTX 5060 Laptop 32.0.16.3004      hardware   ML CC GFX   yes
1   AMD Radeon(TM) 880M Graphics   32.0.31041.1004   integrated ML CC GFX   no
2   Microsoft Basic Render Driver  10.0.26100.9278   software   ML CC GFX   no
```

Count the patterns one driver declares, listing each with `-v`:

```console
$ winml cgc patterns -a nvidia -v
redist: C:\path\to\D3D12 (SDK 720, x64)
NVIDIA GeForce RTX 5060 Laptop GPU: 51 patterns / 63 rules

kernel   12 patterns, 16 rules   declares a jitFunction -- the only kind that claims work
    38  gemm_input_major_expression_epilogue_cluster
    36  gemm_input_major  3 rules
   ...
fusion    4 patterns,  6 rules   collapses a marked cluster into one native op
   200  lora_no_views_output_major  3 rules
   ...
hint      5 patterns,  9 rules   anchors a cluster and sets the order clusters grow in
mark     25 patterns, 27 rules   tags an op so a fusion root can absorb it later
rewrite   5 patterns,  5 rules   graph surgery, so that other patterns can match
```

After a driver update:

```bash
winml cgc adapters                  # current driver versions
winml cgc patterns -a nvidia        # current pattern and rule counts
winml cgc patterns -a nvidia -v     # inspect the current declarations
winml cgc patterns -a nvidia --dump # keep the current declaration
```

Point at a redist from PowerShell:

```powershell
$env:WINML_D3D12_DIR = 'C:\path\to\D3D12'
winml cgc adapters
```

## Options / Props

### Shared flags

| Flag | Short | Default | Description |
| --- | --- | --- | --- |
| `--d3d12-dir` | | `""` | Directory holding `D3D12Core.dll`; overrides every other source. |
| `--verbose` | `-v` | `0` | `-v` INFO, `-vv` DEBUG; also adds raw capability HRESULTs and, under `patterns`, a per-pattern listing. |
| `--quiet` | `-q` | `false` | Errors only on the logging channel; doesn't silence stdout. |
| `--help` | `-h` | — | Show help and exit. |

### `patterns` flags

| Flag | Short | Description |
| --- | --- | --- |
| `--adapter` | `-a` | Adapter by description substring (case-insensitive) or index; without it every adapter is asked. Required by `--dump`. |
| `--dump` | | Write a dump under `./patterns`. Needs `-a`. |
| `--overwrite/--no-overwrite` | | Replace an existing dump directory. |
| `--open` | | Open the pattern atlas in a browser; bare `--open` with `--dump` shows this run's dump; a `patterns.json` path without `--dump` shows that file. |

### Adapter table columns

| Column | Meaning |
| --- | --- |
| `IDX` | Selection index accepted by `patterns -a`. |
| `ATTRIBUTES` | `ML` generic ML, `CC` core compute, `GFX` D3D12 graphics; not MLIR support indicators. |
| `MLIR` | `yes` / `no` from the capability probe, or `?` when it couldn't be asked through a usable redist. |

Probing attempts to create a D3D12 device per adapter. A declaration fetched with `patterns` checks the pattern exchange, not whether a particular model will compile.

### Pattern kinds

| Kind | Meaning |
| --- | --- |
| `kernel` | Declares a `jitFunction`; the only kind that claims work. |
| `fusion` | Collapses a marked cluster into one native op. |
| `hint` | Anchors a cluster and sets the order clusters grow in. |
| `mark` | Tags an op so a fusion root can absorb it later. |
| `rewrite` | Graph surgery so other patterns can match. |

A **pattern** is one `cgc_pattern.pattern` declaration; a **rule** is one match alternative after `any_of` expansion, so the counts can differ. Neither proves broader model coverage or better performance.

### Dump files

| Response | Files written by `--dump` |
| --- | --- |
| Text | `patterns.mlir`, `patterns.json`, `metadata.txt` |
| MLIR bytecode | `patterns.mlirbc`, `metadata.txt` (no counts or `patterns.json`) |
| Empty declaration | `metadata.txt` with `status=empty` |
| No MLIR support | `metadata.txt` with `status=unsupported` |
| Redist or exchange failure | No new dump; exit 1 |

Layout is `patterns/<adapter-slug>/<driver-version>/` relative to the working directory (no output-directory flag). The slug is the lowercased description without `(R)`, `(TM)`, `(C)`, with runs outside `a-z0-9` collapsed to `-`. Adapters with the same slug and driver version share a destination. A non-empty existing directory blocks without `--overwrite`, which removes only the four known dump files.

```ini
adapter=NVIDIA GeForce RTX 5060 Laptop GPU
driver_version=32.0.16.3004
status=dumped
received_encoding=text
text_file=patterns.mlir
bytecode_file=
abi=720
sdk_version=720
redist=C:\path\to\D3D12
patterns=51
rules=63
received_bytes=127117
line_endings=lf
```

### Redist search order

A redist is needed for live queries: an Agility SDK `D3D12Core.dll` of SDK 720 or newer, matching the Python interpreter's architecture. winml-cli doesn't download one.

| # | Source | Where |
| --- | --- | --- |
| 1 | `--d3d12-dir PATH` | When given it is the only candidate. |
| 2 | `$WINML_D3D12_DIR` | Environment; an explicitly named redist is the only candidate. |
| 3 | `$D3D12_DIR` | Environment. |
| 4 | `<venv-parent>/bin/` | Beside `.venv`. |
| 5 | `<worktree>/bin/` | Directory holding `pyproject.toml`. |
| 6 | `<package>/bin/` | Installed `winml` package. |
| 7 | `<site-packages>/bin/` | Directory holding that package. |
| 8 | `<prefix>/bin/` | Environment root. |

Each implicit root is checked as `bin/D3D12/` first, then `bin/`. The SDK version also selects the ABI: 720 uses the GUID exchange, 721+ a `Type` enum with a negotiated IR version (no `--abi` flag).

### Exit codes

| Code | Meaning |
| --- | --- |
| 0 | Completed, including unsupported adapter, empty declaration, no adapters, support unknown, help, or viewer launch. |
| 1 | Live query couldn't complete, dump refused or not written, or atlas asset missing. |
| 2 | Bad arguments (unknown flag, `--dump` without `-a`, `--dump` with a filename to `--open`, unmatched selector, rejected `--open` file). |

## Notes

- **Experimental**, not supported for production use. Requires Windows 11 version 24H2 or later and Windows ML CLI 0.5.0 or later. Listing adapters needs no redist.
- Output examples illustrate the format; names, versions, counts, and HRESULTs depend on the machine, driver, and redist and aren't compatibility guarantees.
- Script use: stdout carries the table and counts, stderr the diagnostics; there is no JSON output flag. A failed multi-adapter run can print partial results, so check the exit code. Read `patterns=` / `rules=` from `metadata.txt` or `patterns.json`.
- `MLIR` `?` for every adapter means no redist was found or D3D12 refused it (`-v` shows where cgc looked). `no` on an expected GPU: check `-v` for device-creation or capability-query results. A failed exchange after claimed support can be a driver/redist ABI mismatch (`DXGI_ERROR_UNSUPPORTED`).
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/command-line/commands/cgc (retrieved 2026-12-23; page updated 2026-11-20)

## Related

- [CGC backend](./cgc-backend.md)
- [CGC setup](./winml-cli-cgc-setup.md)
- [winml sys](./winml-cli-cmd-sys.md)
