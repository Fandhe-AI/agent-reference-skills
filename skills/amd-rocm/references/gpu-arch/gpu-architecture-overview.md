# GPU Architecture Overview

AMD ships two parallel GPU architecture families: **CDNA** (data-center compute, AMD Instinct accelerators) and **RDNA** (client/professional graphics + compute, Radeon). Both trace back to the older **GCN** (Graphics Core Next) lineage. This page indexes the generations and where their documentation lives.

## Signature / Usage

Adapted (not in the official docs): `rocminfo` is the official command; the `grep` filter is added. It shows the gfx target of the local GPU.

```bash
rocminfo | grep -i gfx
```

## Options / Props

| Generation | Family | Flagship products | ISA doc | Microarchitecture guide | Performance counters guide |
| --- | --- | --- | --- | --- | --- |
| CDNA4 | Instinct | MI350X, MI355X, MI350P | AMD CDNA 4 (Instinct MI350 Series) ISA reference | [official page](https://rocm.docs.amd.com/en/docs-10.2.0/reference/gpu-arch/mi350.html) (summary in [cdna-architecture.md](./cdna-architecture.md)) | [mi350-performance-counters.md](./mi350-performance-counters.md) |
| CDNA3 | Instinct | MI300X, MI300A, MI325X | AMD CDNA 3 (Instinct MI300 Series) ISA reference | [mi300-microarchitecture.md](./mi300-microarchitecture.md) | [mi300-mi200-performance-counters.md](./mi300-mi200-performance-counters.md) |
| CDNA2 | Instinct | MI250X, MI250, MI210 | AMD CDNA 2 (Instinct MI200 Series) ISA reference | [mi250-microarchitecture.md](./mi250-microarchitecture.md) | [mi300-mi200-performance-counters.md](./mi300-mi200-performance-counters.md) |
| CDNA (1) | Instinct | MI100 | AMD CDNA (AMD Instinct MI100) ISA reference | [mi100-microarchitecture.md](./mi100-microarchitecture.md) | — |
| RDNA4 | Radeon / Radeon PRO | RX 9000 series, AI PRO R9700 | AMD RDNA 4 ISA reference | — | — |
| RDNA3.5 | Ryzen AI APU | Radeon 890M / 8060S / 860M | AMD RDNA 3.5 ISA reference | — | — |
| RDNA3 | Radeon / Radeon PRO / Ryzen | RX 7000 series, PRO W7900 | AMD RDNA 3 ISA reference | — | — |
| RDNA2 | Radeon / Radeon PRO | RX 6000 series, PRO W6800 | AMD RDNA 2 ISA reference | — | — |
| RDNA (1) | Radeon | RX 5000 series | AMD RDNA ISA reference | — | — |
| GCN5.1 (Vega 7nm) | Instinct | MI50, MI60 | AMD Vega 7nm (Instinct MI50) ISA reference | — | — |
| GCN5.0 (Vega) | Instinct | MI25 | AMD Vega (Instinct MI25) ISA reference | — | — |
| GCN3.0/4.0 | Instinct (legacy) | MI6, MI8 | AMD GCN 3 ISA reference | — | — |

Model-to-`gfx`-target-to-CU-count mapping lives in [gpu-arch-specs.md](./gpu-arch-specs.md). ISA document titles and their PDF locations are indexed in [isa-documentation.md](./isa-documentation.md); do not rely on this page for instruction-level ISA content.

## Notes

- Source: https://rocm.docs.amd.com/en/docs-10.2.0/reference/gpu-arch/index.html ("AMD GPU architecture documentation" index page)
- The GCN version numbers and the MI60, MI8 and MI6 entries come from the GPU specifications table: https://rocm.docs.amd.com/en/docs-10.2.0/reference/gpu-specs.html. The index page names only MI50 and MI25 for Vega, and GCN 3 without a product
- CDNA is the data-center compute architecture. Per the CDNA white paper it removes the fixed-function graphics hardware (rasterization, tessellation, graphics caches, blending, display engine) and keeps dedicated video decoding logic (https://www.amd.com/content/dam/amd/en/documents/instinct-business-docs/white-papers/amd-cdna-white-paper.pdf). RDNA is the client/graphics architecture also used for compute via HIP. Both are programmed through the same HIP/ROCm stack, but target different `gfx` LLVM codes and have different CU internals.
- The official RDNA page lists only ISA references and states that detailed microarchitecture documentation is coming soon; there are no RDNA microarchitecture or counter guides to link
- These are AMD CDNA/RDNA hardware terms (compute unit, wavefront, matrix core, LDS, gfx target) and are distinct from NVIDIA SM / warp / tensor core / shared memory / compute capability terminology.

## Related

- [gpu-arch-specs.md](./gpu-arch-specs.md)
- [cdna-architecture.md](./cdna-architecture.md)
- [rdna-architecture.md](./rdna-architecture.md)
- [isa-documentation.md](./isa-documentation.md)
