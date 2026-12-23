# Install on Linux

Package-manager based installation of ROCm Core SDK 10.2.0 (TheRock-based) on Linux (Ubuntu 24.04.5 example): repository registration, kernel driver, and the `amdrocm10.2` meta package.

## Signature / Usage

1. Register the ROCm repository (Ubuntu 24.04; use `ubuntu2204` or `ubuntu2604` in the URI for 22.04 or 26.04):

```bash
sudo mkdir --parents --mode=0755 /etc/apt/keyrings
wget https://stable.repo.amd.com/rocm/gpg/packages.gpg -O - | \
    gpg --dearmor | sudo tee /etc/apt/keyrings/amdrocm.gpg > /dev/null

sudo tee /etc/apt/sources.list.d/amdrocm-stable.sources << EOF
X-Repo-Id: amdrocm-stable
Types: deb
URIs: https://stable.repo.amd.com/rocm/core/packages/ubuntu2404/
Suites: stable
Components: main
Architectures: amd64
Signed-By: /etc/apt/keyrings/amdrocm.gpg
Enabled: yes
EOF

sudo apt update
```

2. Instinct / Radeon: install the AMD GPU Driver (amdgpu) from the AMD Instinct Data Center GPU Documentation (31.70.1 is recommended for ROCm 10.2.0), then reboot. On Ryzen APUs with Ubuntu 24.04, install the OEM kernel instead, then reboot. The command is the one on the official install page; the official pages disagree on the required kernel version (see Notes), so check the compatibility matrix for the target APU first:

```bash
sudo apt update && sudo apt install linux-oem-24.04d
```

3. Install ROCm Base (runtime) for all supported GPUs. For one GPU architecture use `amdrocm10.2-gfx942` and so on; for development use a development meta package from the table below.

```bash
sudo apt install amdrocm10.2
```

4. Verify:

```bash
rocminfo
amd-smi version
```

## Options / Props

| Install method | Platform | Best for |
| --- | --- | --- |
| Package manager (apt / dnf / zypper) | Linux | Traditional Linux installation; OS managed; auto post-install; system-wide |
| amdgpu-install | Linux | Radeon and Ryzen only; supports graphics packages; use-case driven selection (`--usecase`); ROCm and amdgpu driver bundled |
| pip | Linux, Windows | Python and ML workflows (PyTorch, JAX); auto post-install; Python virtual environment |
| Tarball | Linux, Windows | Self-contained, portable setups; monolithic install; system-wide or custom install directory |
| Runfile | Linux | Self-contained, guided (GUI or CLI); optional offline; packageless; single installer for all GPUs; ROCm and amdgpu driver bundled; auto post-install |

| Meta package | Use case |
| --- | --- |
| `amdrocm10.2` / `amdrocm10.2-<gfx>` | ROCm Base: core runtime environment, to run ROCm applications |
| `amdrocm-core-dev10.2` (deb) / `amdrocm-core-devel10.2` (rpm) | ROCm Developer Essentials: the base plus compilers, CMake configurations, static libraries, and headers |
| `amdrocm-developer-tools10.2` | ROCm Profiler: profilers and related tools |
| `amdrocm-opencl10.2` | ROCm OpenCL: components needed to run OpenCL |
| `amdrocm-core-sdk10.2` | ROCm Full Suite: complete Core SDK including runtimes, compilers, development tools, and dependencies |

## Notes

- Version: ROCm Core SDK 10.2.0 (released 2026-11-18; package names moved from `amdrocm10.1` to `amdrocm10.2`, install path from `/opt/rocm/core-10.1` to `/opt/rocm/core-10.2`). If ROCm 7.2.4 or older is installed, uninstall it before proceeding
- The kernel driver is no longer installed through `amdgpu-install` in the package-manager flow: for Instinct and Radeon, follow the AMD GPU Driver (amdgpu) install pages in the AMD Instinct Data Center GPU Documentation (amdgpu 31.70.1 is the recommended driver for ROCm 10.2.0; 31.70.0 has known issues that 31.70.1 fixes). Supported Ryzen APUs use the kernel driver that comes with the Ubuntu kernel (26.04.1: inbox kernel 7.0; 24.04.5: OEM kernel, see the next note; add `--no-dkms` when using `amdgpu-install` on them). The `amdgpu-install` path (package `amdgpu-install_31.70.1.317001-1_all.deb` from `repo.radeon.com/amdgpu-install/31.70.1/`) is for Radeon and Ryzen only, for example `sudo amdgpu-install --usecase=rocm,graphics --gfxversion=auto`
- Source inconsistency for Ryzen APUs on Ubuntu 24.04.5: the install page requires OEM kernel 6.14 or newer, the driver table in the release notes lists OEM kernel 6.17.0-1032 or later, and the operating system table lists HWE 7.0. Check the compatibility matrix for the target APU
- Before running `amdgpu-install`, enable "Above 4G Decoding" in the BIOS settings
- Install directory is `/opt/rocm/core-10.2` with `/opt/rocm` symlinks from the `amdrocm` meta package. Post-install environment exports (`ROCM_PATH`, `PATH`, `LD_LIBRARY_PATH`) are only documented for the tarball install (`$ROCM_PATH/bin`, `$ROCM_PATH/lib`); package-manager, pip, and runfile installs are marked "auto post-install"
- Runfile Installer: `wget https://stable.repo.amd.com/rocm/core/linux-installers/rocm-installer-10.2.0-6.run`, then `bash rocm-installer-10.2.0-6.run deps=install amdgpu` installs the driver (reboot afterwards) and `bash rocm-installer-10.2.0-6.run deps=install rocm gfx=all gpu-access=user` installs ROCm
- GPU access: add the user to the `render` and `video` groups (`sudo usermod -a -G render,video "$LOGNAME"`, then reboot; the quotes are added to the official command) or install the udev rules from the install page. Those rules set `MODE="0666"`, which gives every user on the system access to the GPUs
- ASAN builds: packages are named `amdrocm-asan10.2` or `amdrocm-asan10.2-gfxXYZ`, come from the separate `amdrocm-stable-asan` repository (`https://stable.repo.amd.com/rocm/core/packages-asan/<distro>/`, e.g. `.../packages-asan/ubuntu2404/` for Ubuntu 24.04 or `.../packages-asan/rhel9/x86_64` for RHEL 9), and install to `/opt/rocm/core-asan-10.2`
- Uninstall: `sudo apt autoremove amdrocm10.2` (or the per-architecture package), then remove `/etc/apt/sources.list.d/amdrocm-stable.sources`
- The GPG key and repositories come only from the official AMD hosts (`stable.repo.amd.com`, and `repo.radeon.com` for the `amdgpu-install` path); do not substitute a third-party mirror or PPA. Resolve the current version and codename against the official install docs rather than hardcoding this snippet long-term
- Previously documented (ROCm 7.2.4-era) flow with `amdgpu-install_7.2.4.70204-1_all.deb`, `amdgpu-dkms`, and `sudo apt install rocm` is superseded for Core SDK 10.2.0
- Source: https://rocm.docs.amd.com/en/docs-10.2.0/install/rocm.html, https://rocm.docs.amd.com/en/docs-10.2.0/install/asan.html and https://rocm.docs.amd.com/en/docs-10.2.0/about/transition-guide-TheRock.html. 10.2.0 Runfile Installer additions: HPC SDK (hipTensor, rocALUTION) components, SLES 16.1 / RHEL 9.9 / RHEL 10.3, various Ryzen APUs, improved multi-GPU detection
- For deep-learning framework installs (PyTorch/TensorFlow/JAX/DGL) see [install-deep-learning-frameworks.md](./install-deep-learning-frameworks.md); for containers/Spack see [install-docker-spack.md](./install-docker-spack.md)

## Related

- [Install on Windows](./install-windows.md)
- [Compatibility and Release History](./compatibility-and-release-history.md)
