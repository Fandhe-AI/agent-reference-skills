# HIPIFY (hipify-clang / hipify-perl)

HIPIFY is the tool family (a separate `ROCm/HIPIFY` project) that automatically translates CUDA source code into HIP C++, either via a Clang-based AST tool (`hipify-clang`) or a regex-based Perl script (`hipify-perl`).

## Signature / Usage

```bash
./hipify-clang square.cu --cuda-path=/usr/local/cuda-12.9 -I /usr/local/cuda-12.9/samples/common/inc

hipify-perl square.cu -o square.cu.hip
```

## Options / Props

| Tool / Option | Description |
| --- | --- |
| `hipify-clang <file.cu> --cuda-path=<dir> [-I ...] [-D ...] [-- <clang-args>]` | Parses CUDA into an AST and applies transformation matchers; requires CUDA 7.0 or later (latest supported: 13.2.0) and LLVM+Clang 4.0.0 or later (recommended: 22.1.8); the versions must match, e.g. CUDA 12.9.1 with LLVM 21.1.0-22.1.8, and CUDA 13.2.0 with LLVM 23.0.0git |
| `hipify-clang file1.cu file2.cu ... --cuda-path=<dir>` | Processes multiple files in one invocation |
| `hipify-clang <file> --cuda-path=<dir> -- -std=c++17` | Passes additional compiler flags (e.g. C++ standard) after `--` |
| `--print-stats` / `--print-stats-csv` | Prints or exports conversion statistics |
| `hipify-perl <file> -o <output>` | Regex-based translation with no external dependency (no CUDA install, no validation of CUDA correctness required); generated from `hipify-clang`'s rule set |
| `reference/hipify-clang-cmd` / `reference/hipify-perl-cmd` | Full CLI flag reference for each tool |
| `reference/supported_apis` | Aggregate CUDA API support-status tables (see below) |
| `reference/hip_supported_apis`, `reference/roc_supported_apis`, `reference/hip_roc_supported_apis` | CUDA APIs supported by the HIP libraries, by the ROC libraries, and by both |

## Notes

- Prefer `hipify-clang` for anything beyond trivial files: it parses complex constructs (macro expansion, namespaces, templates, host/device differentiation) that `hipify-perl` cannot reliably handle; `hipify-perl`'s advantage is zero dependencies and no requirement for valid/compilable CUDA input.
- HIPIFY publishes 23 generated comparison tables under `docs/reference/tables/`; there is no index page for that directory, so open a table directly, for example `CUDA_Runtime_API_functions_supported_by_HIP.md`, `CUDA_Driver_API_functions_supported_by_HIP.md`, `CUDA_Device_API_supported_by_HIP.md`, `CUDA_RTC_API_supported_by_HIP.md`, `CUDNN_API_supported_by_MIOPEN.md`, `CUFFT_API_supported_by_HIP.md`, or `CUTENSOR_API_supported_by_HIP.md`.
- cuBLAS, cuRAND, cuSOLVER, and cuSPARSE each have three tables: `<LIB>_API_supported_by_HIP.md`, `<LIB>_API_supported_by_ROC.md`, and `<LIB>_API_supported_by_HIP_and_ROC.md`.
- `hipify-perl` options take a single dash (`-examine`, `-inplace`, `-print-stats`); `hipify-clang` options take two (`--examine`, `--inplace`, `--print-stats`). `--examine` combines `--no-output` and `--print-stats`.
- Source: https://github.com/ROCm/HIPIFY/blob/therock-10.2/docs/how-to/hipify-clang.rst
- Source: https://github.com/ROCm/HIPIFY/blob/therock-10.2/docs/how-to/hipify-perl.rst
- Source: https://github.com/ROCm/HIPIFY/blob/therock-10.2/docs/reference/supported_apis.md
- Source: https://github.com/ROCm/HIPIFY/blob/therock-10.2/docs/reference/tables/CUDA_Runtime_API_functions_supported_by_HIP.md

## Related

- [porting-cuda-to-hip.md](./porting-cuda-to-hip.md)
- [cuda-to-hip-api-comparison.md](./cuda-to-hip-api-comparison.md)
