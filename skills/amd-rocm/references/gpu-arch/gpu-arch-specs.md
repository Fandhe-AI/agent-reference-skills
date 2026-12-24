# GPU Architecture Specs

Product-name → architecture → LLVM target (`gfx` code) → compute-unit-count mapping for AMD Instinct, Radeon PRO, Radeon, and Ryzen AI (APU) GPUs. Use this to pick `--offload-arch` for `hipcc` or to interpret `rocminfo` output.

## Signature / Usage

Adapted (not in the official docs): minimal compile command for this LLVM target.

```bash
hipcc --offload-arch=gfx942 kernel.hip -o kernel
```

## Options / Props

### AMD Instinct GPUs

| Name | Architecture | LLVM target | VRAM (GiB) | Compute Units | Wavefront Size | L2 Cache (MiB) |
| --- | --- | --- | --- | --- | --- | --- |
| MI355X | CDNA4 | gfx950 | 288 | 256 (32 per XCD) | 64 | 32 (4 per XCD) |
| MI350X | CDNA4 | gfx950 | 288 | 256 (32 per XCD) | 64 | 32 (4 per XCD) |
| MI350P | CDNA4 | gfx950 | 144 | 128 (32 per XCD) | 64 | 16 (4 per XCD) |
| MI325X | CDNA3 | gfx942 | 256 | 304 (38 per XCD) | 64 | 32 (4 per XCD) |
| MI300X | CDNA3 | gfx942 | 192 | 304 (38 per XCD) | 64 | 32 (4 per XCD) |
| MI300A | CDNA3 | gfx942 | 128 | 228 (38 per XCD) | 64 | 24 (4 per XCD) |
| MI250X | CDNA2 | gfx90a | 128 | 220 (110 per GCD) | 64 | 16 (8 per GCD) |
| MI250 | CDNA2 | gfx90a | 128 | 208 (104 per GCD) | 64 | 16 (8 per GCD) |
| MI210 | CDNA2 | gfx90a | 64 | 104 | 64 | 8 |
| MI100 | CDNA | gfx908 | 32 | 120 | 64 | 8 |
| MI60 | GCN5.1 | gfx906 | 32 | 64 | 64 | 4 |
| MI50 (32GB) | GCN5.1 | gfx906 | 32 | 60 | 64 | 4 |
| MI50 (16GB) | GCN5.1 | gfx906 | 16 | 60 | 64 | 4 |
| MI25 | GCN5.0 | gfx900 | 16 | 64 | 64 | 4 |
| MI8 | GCN3.0 | gfx803 | 4 | 64 | 64 | 2 |
| MI6 | GCN4.0 | gfx803 | 16 | 36 | 64 | 2 |

### AMD Radeon PRO GPUs

| Name | Architecture | LLVM target | VRAM (GiB) | Compute Units | Wavefront Size | Infinity Cache (MiB) |
| --- | --- | --- | --- | --- | --- | --- |
| Radeon AI PRO R9700S | RDNA4 | gfx1201 | 32 | 64 | 32 or 64 | 64 |
| Radeon AI PRO R9700 | RDNA4 | gfx1201 | 32 | 64 | 32 or 64 | 64 |
| Radeon AI PRO R9600D | RDNA4 | gfx1201 | 32 | 48 | 32 or 64 | 48 |
| Radeon AI PRO R9600 | RDNA4 | gfx1201 | 32 | 48 | 32 or 64 | 48 |
| Radeon PRO W7900D | RDNA3 | gfx1100 | 48 | 96 | 32 or 64 | 96 |
| Radeon PRO V710 | RDNA3 | gfx1101 | 28 | 54 | 32 or 64 | 56 |
| Radeon PRO W7900 Dual Slot | RDNA3 | gfx1100 | 48 | 96 | 32 or 64 | 96 |
| Radeon PRO W7900 | RDNA3 | gfx1100 | 48 | 96 | 32 or 64 | 96 |
| Radeon PRO W7800 48GB | RDNA3 | gfx1100 | 48 | 70 | 32 or 64 | 96 |
| Radeon PRO W7800 | RDNA3 | gfx1100 | 32 | 70 | 32 or 64 | 64 |
| Radeon PRO W7700 | RDNA3 | gfx1101 | 16 | 48 | 32 or 64 | 64 |
| Radeon PRO W6800 | RDNA2 | gfx1030 | 32 | 60 | 32 or 64 | 128 |
| Radeon PRO V620 | RDNA2 | gfx1030 | 32 | 72 | 32 or 64 | 128 |

### AMD Radeon GPUs

| Name | Architecture | LLVM target | VRAM (GiB) | Compute Units | Wavefront Size | Infinity Cache (MiB) |
| --- | --- | --- | --- | --- | --- | --- |
| Radeon RX 9070 XT | RDNA4 | gfx1201 | 16 | 64 | 32 or 64 | 64 |
| Radeon RX 9070 GRE | RDNA4 | gfx1201 | 16 | 48 | 32 or 64 | 48 |
| Radeon RX 9070 | RDNA4 | gfx1201 | 16 | 56 | 32 or 64 | 64 |
| Radeon RX 9060 XT LP | RDNA4 | gfx1200 | 16 | 32 | 32 or 64 | 32 |
| Radeon RX 9060 XT | RDNA4 | gfx1200 | 16 | 32 | 32 or 64 | 32 |
| Radeon RX 9060 | RDNA4 | gfx1200 | 8 | 28 | 32 or 64 | 32 |
| Radeon RX 9050 | RDNA4 | gfx1200 | 8 | 16 | 32 or 64 | 32 |
| Radeon RX 9050 (4GB) | RDNA4 | gfx1200 | 4 | 16 | 32 or 64 | 16 |
| Radeon RX 7900 XTX | RDNA3 | gfx1100 | 24 | 96 | 32 or 64 | 96 |
| Radeon RX 7900 XT | RDNA3 | gfx1100 | 20 | 84 | 32 or 64 | 80 |
| Radeon RX 7900 GRE | RDNA3 | gfx1100 | 16 | 80 | 32 or 64 | 64 |
| Radeon RX 7800 XT | RDNA3 | gfx1101 | 16 | 60 | 32 or 64 | 64 |
| Radeon RX 7700 | RDNA3 | gfx1101 | 16 | 40 | 32 or 64 | 64 |
| Radeon RX 7700 XT | RDNA3 | gfx1101 | 12 | 54 | 32 or 64 | 48 |
| Radeon RX 7600 | RDNA3 | gfx1102 | 8 | 32 | 32 or 64 | 32 |

### AMD Ryzen APUs (one example per graphics model; the official table lists more processors)

| Name | Graphics model | Architecture | LLVM target | Compute Units | Infinity Cache (MiB) |
| --- | --- | --- | --- | --- | --- |
| AMD Ryzen 7 7840U | Radeon 780M | RDNA3 | gfx1103 | 12 | 0 |
| AMD Ryzen 5 PRO 230 | Radeon 760M | RDNA3 | gfx1103 | 8 | 0 |
| AMD Ryzen 7 217 | Radeon 740M | RDNA3 | gfx1103 | 4 | 0 |
| AMD Ryzen AI 9 HX 375 | Radeon 890M | RDNA3.5 | gfx1150 | 16 | 0 |
| AMD Ryzen AI 9 365 | Radeon 880M | RDNA3.5 | gfx1150 | 12 | 0 |
| AMD Ryzen AI Max+ PRO 395 | Radeon 8060S | RDNA3.5 | gfx1151 | 40 | 32 |
| AMD Ryzen AI 7 350 | Radeon 860M | RDNA3.5 | gfx1152 | 8 | 0 |
| AMD Ryzen AI 5 340 | Radeon 840M | RDNA3.5 | gfx1152 | 4 | 0 |
| AMD Ryzen AI 5 330 | Radeon 820M | RDNA3.5 | gfx1152 | 2 | 0 |

VRAM for Ryzen APUs is dynamically allocated from system memory plus a carveout (not a fixed dedicated pool).

## Notes

- The compile command is adapted because the source page has no code; `--offload-arch` is the documented target option
- Source: https://rocm.docs.amd.com/en/docs-10.2.0/reference/gpu-specs.html (ROCm Core SDK 10.2.0). Only compute-relevant columns are reproduced here (VGPR/SGPR file sizes and per-cache-level KiB breakdowns are omitted; consult the source page for the full column set).
- The official 10.2.0 pages disagree on some Ryzen AI targets: the specs table lists Ryzen AI 5 PRO 435, 5 435, 5 430 and 7 445 as gfx1152, while the release notes list them as gfx1153. Read the target of the actual device with `rocminfo` before choosing `--offload-arch`
- `gfx90a` (CDNA2) and `gfx942` (CDNA3) are also the values passed to `--offload-arch` / seen in `rocminfo` / `hipDeviceProp_t::gcnArchName`.
- MI300A is an APU (GPU + CPU CCDs on one package); MI300X is GPU-only — hence MI300A's lower CU/L2 count in the same `gfx942` family.
- These are AMD CDNA/RDNA hardware terms (compute unit, wavefront, gfx target) and are distinct from NVIDIA SM / warp / compute capability terminology.

## Related

- [gpu-architecture-overview.md](./gpu-architecture-overview.md)
- [mi300-microarchitecture.md](./mi300-microarchitecture.md)
- [mi250-microarchitecture.md](./mi250-microarchitecture.md)
- [mi100-microarchitecture.md](./mi100-microarchitecture.md)
- [precision-support.md](./precision-support.md)
