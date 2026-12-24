# ISA Documentation

Index of AMD's official per-generation Instruction Set Architecture (ISA) reference documents. This page records document titles, the generation each covers, and the official URL only; it contains no instruction-level content (opcodes, encodings, operand formats). For instruction-level detail, download the PDF directly or use the [machine-readable ISA](./machine-readable-isa.md) XML specifications instead.

## Signature / Usage

Adapted (not in the official docs): `rocminfo` is the official command; the `grep` filter is added. Identify the gfx target first (see `gpu-arch-specs.md`), then look up its ISA document below.

```bash
rocminfo | grep -i gfx
```

## Options / Props

| Generation | Document title | URL |
| --- | --- | --- |
| RDNA4 | AMD RDNA 4 ISA | https://gpuopen.com/download/rdna4-instruction-set-architecture.pdf |
| RDNA3.5 | AMD RDNA 3.5 ISA | https://gpuopen.com/download/rdna35_instruction_set_architecture.pdf |
| RDNA3 | AMD RDNA 3 ISA | https://gpuopen.com/download/rdna3-shader-instruction-set-architecture-feb-2023.pdf |
| RDNA2 | AMD RDNA 2 ISA | https://gpuopen.com/download/rdna2-shader-instruction-set-architecture.pdf |
| RDNA (1) | AMD RDNA ISA | https://gpuopen.com/download/RDNA_Shader_ISA_25September2020.pdf |
| CDNA4 | AMD CDNA 4 (Instinct MI350 Series) ISA reference | https://www.amd.com/content/dam/amd/en/documents/instinct-tech-docs/instruction-set-architectures/amd-instinct-cdna4-instruction-set-architecture.pdf |
| CDNA3 | AMD CDNA 3 (Instinct MI300 Series) ISA reference | https://www.amd.com/content/dam/amd/en/documents/instinct-tech-docs/instruction-set-architectures/amd-instinct-mi300-cdna3-instruction-set-architecture.pdf |
| CDNA2 | AMD CDNA 2 (Instinct MI200 Series) ISA reference | https://www.amd.com/system/files/TechDocs/instinct-mi200-cdna2-instruction-set-architecture.pdf |
| CDNA (1) | AMD CDNA (AMD Instinct MI100) ISA reference | https://www.amd.com/system/files/TechDocs/instinct-mi100-cdna1-shader-instruction-set-architecture%C2%A0.pdf |
| Vega 7nm | AMD Vega 7nm (Instinct MI50) ISA reference | https://www.amd.com/system/files/TechDocs/vega-7nm-shader-instruction-set-architecture.pdf |
| Vega | AMD Vega (Instinct MI25) ISA reference | https://www.amd.com/system/files/TechDocs/vega-shader-instruction-set-architecture.pdf |
| GCN3 | AMD GCN 3 ISA | https://www.amd.com/system/files/TechDocs/gcn3-instruction-set-architecture.pdf |

## Notes

- The RDNA and CDNA links above return PDF files directly. The Vega 7nm, Vega and GCN 3 links redirect to the `docs.amd.com` document viewer, which needs a browser with JavaScript
- GPUOpen also lists a CDNA 5 ISA PDF: https://www.amd.com/content/dam/amd/en/documents/instinct-tech-docs/instruction-set-architectures/amd-instinct-cdna5-instruction-set-architecture.pdf. CDNA 5 is not in the ROCm 10.2.0 architecture index or GPU specifications table
- The official "AMD RDNA architecture" (https://rocm.docs.amd.com/en/docs-10.2.0/reference/gpu-arch/rdna.html) and "AMD GCN and Vega architectures" (https://rocm.docs.amd.com/en/docs-10.2.0/reference/gpu-arch/gcn-vega.html) pages list ISA references only and state that detailed microarchitecture documentation is coming soon
- Source: https://rocm.docs.amd.com/en/docs-10.2.0/reference/gpu-arch/index.html and https://gpuopen.com/amd-gpu-architecture-programming-documentation/
- White papers (architecture overviews, not instruction references): [CDNA](https://www.amd.com/content/dam/amd/en/documents/instinct-business-docs/white-papers/amd-cdna-white-paper.pdf), [CDNA 2](https://www.amd.com/content/dam/amd/en/documents/instinct-business-docs/white-papers/amd-cdna2-white-paper.pdf), [CDNA 3](https://www.amd.com/content/dam/amd/en/documents/instinct-tech-docs/white-papers/amd-cdna-3-white-paper.pdf), [CDNA 4](https://www.amd.com/content/dam/amd/en/documents/instinct-tech-docs/white-papers/amd-cdna-4-architecture-whitepaper.pdf)
- For instruction-level detail (opcodes, encodings, operands), open the PDF or use [machine-readable-isa.md](./machine-readable-isa.md)

## Related

- [machine-readable-isa.md](./machine-readable-isa.md)
- [gpu-architecture-overview.md](./gpu-architecture-overview.md)
- [gpu-arch-specs.md](./gpu-arch-specs.md)
