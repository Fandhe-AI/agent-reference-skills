# RDNA Architecture

RDNA is AMD's client/professional graphics-and-compute GPU architecture family (Radeon, Radeon PRO, and Ryzen AI integrated graphics), as distinct from the data-center-only CDNA family. RDNA GPUs are also valid HIP compute targets; ROCm treats them as regular `gfx1xxx` offload targets.

## Signature / Usage

Adapted (not in the official docs): `rocminfo` is the official command; the `grep` filter is added. It shows the gfx target; for example, `gfx1100` is RDNA3 (Radeon PRO W7900 family).

```bash
rocminfo | grep -i gfx
```

## Options / Props

| Generation | LLVM targets | Example products | Wavefront | Infinity Cache |
| --- | --- | --- | --- | --- |
| RDNA4 | gfx1200, gfx1201 | Radeon AI PRO R9700/R9700S/R9600D/R9600, Radeon RX 9000 series | 32 or 64 | 16-64 MiB |
| RDNA3.5 | gfx1150, gfx1151, gfx1152, gfx1153 | Ryzen AI (Radeon 890M/8060S/860M) | 32 or 64 | 32 MiB on gfx1151, 0 on the others |
| RDNA3 | gfx1100, gfx1101, gfx1102, gfx1103 | Radeon PRO W7900/W7800/W7700, Radeon RX 7000 series, Ryzen (Radeon 780M) | 32 or 64 | 32-96 MiB (discrete), 0 (gfx1103) |
| RDNA2 | gfx1030 | Radeon PRO W6800, Radeon PRO V620 | 32 or 64 | 128 MiB |
| RDNA (1) | (not in the ROCm 10.2.0 specs table) | Radeon RX 5000 series | 32 or 64 | — |

CU counts, VRAM and Infinity Cache per product are in [gpu-arch-specs.md](./gpu-arch-specs.md).

## Notes

- RDNA can execute in **wave32** or wave64, whereas CDNA and GCN use wave64. Per the GPUOpen RDNA performance guide (written for DirectX 12/Vulkan): "RDNA runs shader threads in groups of 32 known as wave32," compared to "GCN runs shader threads in groups of 64 known as wave64."
- A **WGP** (workgroup processor) contains two CUs, each with two SIMD32 units, and the LDS is attached to the WGP. In CU mode wavefronts of a workgroup stay on one CU with half of the LDS; in WGP mode they spread over all four SIMD32 units and share the LDS. HIPRTC assumes WGP mode by default for RDNA GPUs and `-mcumode` overrides it (https://rocm.docs.amd.com/projects/HIP/en/docs-10.2.0/how-to/hip_rtc.html)
- The specs table names RDNA's per-CU caches `L0`, where CDNA uses `L1`: RDNA goes `L0` → graphics L1 → `L2` → Infinity Cache. Graphics L1 is listed as N/A for RDNA4
- Source: https://rocm.docs.amd.com/en/docs-10.2.0/reference/gpu-specs.html, https://rocm.docs.amd.com/en/docs-10.2.0/reference/gpu-arch/rdna.html and https://gpuopen.com/learn/rdna-performance-guide/. The official RDNA page lists only the ISA references for RDNA 4, 3.5, 3, 2 and 1 and states that detailed microarchitecture documentation is coming soon; see [isa-documentation.md](./isa-documentation.md) for the PDFs
- These are AMD RDNA hardware terms (compute unit, WGP, wave32, Infinity Cache, gfx target) and are distinct from NVIDIA SM / warp / shared memory / compute capability terminology.

## Related

- [gpu-architecture-overview.md](./gpu-architecture-overview.md)
- [gpu-arch-specs.md](./gpu-arch-specs.md)
- [cdna-architecture.md](./cdna-architecture.md)
- [isa-documentation.md](./isa-documentation.md)
