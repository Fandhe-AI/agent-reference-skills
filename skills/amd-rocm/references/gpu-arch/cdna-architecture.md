# CDNA Architecture

CDNA (Compute DNA) is AMD's data-center GPU architecture family (Instinct MI-series accelerators), designed for HPC and AI rather than graphics. From CDNA2 onward the larger products combine several compute dies in one package (GCDs in CDNA2, XCDs in CDNA3 and CDNA4), and each compute unit carries matrix cores in addition to its scalar and vector units.

## Signature / Usage

Adapted (not in the official docs): `rocminfo` is the official command; the `grep` filter is added. It shows the gfx target; for example, `gfx942` is CDNA3 (MI300 series).

```bash
rocminfo | grep -i gfx
```

## Options / Props

| Generation | Products | Compute layout | CU/wavefront | Matrix Core |
| --- | --- | --- | --- | --- |
| CDNA (1) | MI100, gfx908 | 8 Shader Engines × 15 CU = 120 CU | 64-wide wavefront, 4 SIMD units/CU | FP32 matrix 46.1 TFLOPS, FP16 matrix 184.6 TFLOPS, BF16 matrix 92.3 TFLOPS (MI100 peak) |
| CDNA2 | MI250X/MI250/MI210, gfx90a | 2 GCDs (Graphics Compute Dies) per OAM package on MI250X (110 CU/GCD) and MI250 (104 CU/GCD); one GCD on MI210 (104 CU) | 64-wide wavefront, 4 SIMD units/CU | FP64 matrix 90.5 TFLOPS vs FP64 vector 45.3 TFLOPS (MI250 OAM peak) |
| CDNA3 | MI300X/MI325X/MI300A, gfx942 | 8 XCDs (MI300X, MI325X) or 6 XCDs + 3 CCDs (MI300A, CPU+GPU APU), 40 CU/XCD (38 active) | 64-wide wavefront | ~3x FP16/BF16 throughput and ~6.8x INT8 throughput vs MI250X |
| CDNA4 | MI350X/MI355X/MI350P, gfx950 | 8 XCDs / 256 CU (MI350X, MI355X) or 4 XCDs / 128 CU (MI350P), 36 CU/XCD (32 active) | 64-wide wavefront | Adds OCP micro-scaling formats MXFP8, MXFP6 and MXFP4; twice the execution resources of CDNA3 for 16-bit and smaller types (see [precision-support.md](./precision-support.md)) |

L2 cache sizes per product are tabulated in [gpu-arch-specs.md](./gpu-arch-specs.md).

## Notes

- Source: https://rocm.docs.amd.com/en/docs-10.2.0/reference/gpu-arch/mi100.html, https://rocm.docs.amd.com/en/docs-10.2.0/reference/gpu-arch/mi250.html, https://rocm.docs.amd.com/en/docs-10.2.0/reference/gpu-arch/mi300.html, https://rocm.docs.amd.com/en/docs-10.2.0/reference/gpu-arch/mi350.html and https://rocm.docs.amd.com/en/docs-10.2.0/reference/gpu-specs.html (CU counts, wavefront sizes); this page combines them into one cross-generation summary
- Per-generation detail: [mi100-microarchitecture.md](./mi100-microarchitecture.md), [mi250-microarchitecture.md](./mi250-microarchitecture.md), [mi300-microarchitecture.md](./mi300-microarchitecture.md). MI350 Series has an official microarchitecture page (`mi350.html` above); this skill has no separate page for it
- CDNA3's chiplet design connects XCDs (and, for MI300A, CCDs) via AMD Infinity Fabric. MI300X forms a fully connected 8-GPU node via 7 Infinity Fabric links per GPU; MI350X and MI355X use the same fully connected 8-GPU topology, and MI350P is a PCIe card (up to eight per server)
- MI300A is an APU package (GPU XCDs + CPU CCDs sharing unified memory); MI300X is GPU-only. Both use the same `gfx942` ISA.
- MI250 (CDNA2) inter-GCD bandwidth: 4 Infinity Fabric links at 25 GT/s ≈ 200 GB/s per direction (400 GB/s bidirectional) between the two GCDs in one OAM; external GPU-to-GPU links are 16-wide at 25 GT/s (~50 GB/s per link, 100 GB/s bidirectional).
- All CDNA generations use a fixed 64-thread wavefront (wave64), unlike RDNA's configurable wave32/wave64 — see [rdna-architecture.md](./rdna-architecture.md).
- These are AMD CDNA hardware terms (compute unit, XCD/GCD chiplet, matrix core, Infinity Fabric, wave64) and are distinct from NVIDIA SM / warp / tensor core / NVLink terminology.

## Related

- [mi100-microarchitecture.md](./mi100-microarchitecture.md)
- [mi250-microarchitecture.md](./mi250-microarchitecture.md)
- [mi300-microarchitecture.md](./mi300-microarchitecture.md)
- [gpu-arch-specs.md](./gpu-arch-specs.md)
- [precision-support.md](./precision-support.md)
