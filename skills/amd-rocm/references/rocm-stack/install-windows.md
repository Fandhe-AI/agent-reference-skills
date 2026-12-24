# Install on Windows

ROCm Core SDK 10.2.0 installs on Windows with pip or a tarball. The older **HIP SDK for Windows** is a separate product that bundles the AMD GPU driver, HIP runtime, and HIP libraries in one installer.

## Signature / Usage

```bat
py -3.12 -m venv .venv
.venv\Scripts\activate
python -m pip install --index-url https://stable.repo.amd.com/rocm/whl-next/ "rocm[libraries,device-all]==10.2.0"
hipinfo
```

## Options / Props

HIP SDK for Windows documentation:

| Doc section | Covers |
| --- | --- |
| Installation | System requirements and setup procedure for the installer |
| Conceptual | ROCm component support in HIP SDK; deployment approaches for different use cases |
| How-to | Using the ROCm Debugger for Windows |
| About | Release notes and versioning |

## Notes

- **ROCm Core SDK 10.2.0 on Windows**: Windows 11 25H2, Radeon and Ryzen only (WSL2 is a Technical preview). It installs in two forms: pip into a virtual environment (`py -3.12 -m venv .venv`, then `python -m pip install --index-url https://stable.repo.amd.com/rocm/whl-next/ "rocm[libraries,device-all]==10.2.0"`, or `device-gfx<N>` per architecture; verify with `rocm-sdk test` and `hipinfo`), or tarball extracted to `C:\TheRock\build` (`therock-dist-windows-multiarch-10.2.0.tar.gz` from `https://stable.repo.amd.com/rocm/core/tarball/`). For the tarball, set `HIP_DEVICE_LIB_PATH`, `HIP_PATH`, `HIP_PLATFORM`, `LLVM_PATH` (with `setx ... /M` from an administrator prompt) and add `C:\TheRock\build\bin;C:\TheRock\build\lib\llvm\bin` to `PATH`
- Windows prerequisites: remove any existing HIP SDK for Windows installation and other conflicting AMD graphics software first; turn off WDAG (Windows Defender Application Guard) and SAC (Smart App Control); install AMD Software: Adrenalin Edition. Do not replace or copy the ROCm compiler and runtime DLLs to System32, as this can cause conflicts
- HIP 7.17.0 Windows change: the maximum memory-allocation aperture size is increased to 4 TiB (release notes). HIP 7.16.0 Windows change: `hipExtHostRegisterCoarseGrained` passed to `hipHostRegister` is honored on Windows APUs with unified memory; fine-grain (uncached) is now the default, coarse-grain applies only when requested explicitly
- **HIP SDK for Windows** is the older product; its documentation is at 7.2.0. It is versioned separately from ROCm Core SDK 10.2.0, so do not assume feature parity
- Source: https://rocm.docs.amd.com/en/docs-10.2.0/install/rocm.html, https://rocm.docs.amd.com/en/docs-10.2.0/about/release-notes.html and https://rocm.docs.amd.com/projects/install-on-windows/en/latest/index.html (HIP SDK for Windows; repository `ROCm/rocm-install-on-windows`)
- Known issue (10.2.0): AI workloads under WSL2 on Ryzen APUs might fail with an illegal memory access error (TheRock GitHub issue #10097). Workaround: use ROCm 10.1.0 or the latest ROCm 10.3.0 nightly build
- Component support on Windows is a subset: the 10.2.0 release notes list RCCL, rocSHMEM, rocDecode, rocJPEG, RPP, hipFile, ROCr Runtime, rocminfo, ROCdbgapi, ROCgdb, ROCr Debug Agent, the profilers, AMD SMI and RDC as Linux only. The rocDecode 1.12.0 changelog in the same release notes, however, adds initial Windows support

## Related

- [Install on Linux](./install-linux.md)
- [Compatibility and Release History](./compatibility-and-release-history.md)
