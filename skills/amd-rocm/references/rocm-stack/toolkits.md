# Toolkits

Open-source collections of ROCm-accelerated libraries for building high-performance domain-specific applications, the fourth top-level section of the ROCm docs landing page.

## Signature / Usage

Adapted (not in the official docs): this list is compiled from the landing page.

```text
Available toolkits (ROCm Core SDK 10.2.0 landing page):
  - AMD Data Science
  - AMD Finance
  - AMD Life Science
  - AMD LLMExt
  - AMD Simulation
```

## Options / Props

| Toolkit | Domain |
| --- | --- |
| AMD Data Science | Data-science workloads accelerated on ROCm |
| AMD Finance | Financial-computing workloads accelerated on ROCm |
| AMD Life Science | Life-science / bioinformatics workloads accelerated on ROCm |
| AMD LLMExt | Large language model extensions/tooling on ROCm |
| AMD Simulation | Simulation workloads accelerated on ROCm |

## Notes

- Source: https://rocm.docs.amd.com/en/docs-10.2.0/index.html
- ROCm Core SDK 10.2.0; the landing page names the toolkits "AMD ..." (the navigation bar writes AMD LLMExt as "AMD LLM Extension"). The 10.2.0 site navigation also lists ROCm.AI (AMD Skills, Hyperloom, ROCm CLI) as top-level sites, mentioned here by name only. Each toolkit is its own open-source library collection layered on top of the Core SDK (math/compute libraries, HIP runtime); this page is a catalog entry point, not a per-toolkit API reference
- Toolkit-level API detail is out of scope for `rocm-stack` — the underlying Core SDK libraries each toolkit builds on are covered in [math-compute-libraries.md](./math-compute-libraries.md) and [communication-libraries.md](./communication-libraries.md)

## Related

- [What is ROCm](./what-is-rocm.md)
- [AI Ecosystem](./ai-ecosystem.md)
