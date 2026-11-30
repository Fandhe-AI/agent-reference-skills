---
source: https://docs.cloud.google.com/architecture/framework/perspectives/fsi
---

# Well-Architected Framework: Financial services (FS) perspective

Overview of the financial services (FS) perspective of the Google Cloud Well-Architected Framework. It describes principles and recommendations to design, build, and manage FS applications in Google Cloud that meet operational, security, reliability, cost, and performance goals. The target audience is decision makers, architects, administrators, developers, and operators who design, build, deploy, and maintain FS workloads in Google Cloud. Example FS organizations: banks, payment infrastructure players, insurance providers, and capital market operators.

## Signature / Usage

### Scope and framing

- FS organizations have specific considerations, particularly for architecture and resilience, "primarily driven by regulatory, risk, and performance requirements".
- The document provides high-level guidance based on design considerations observed across a wide range of FS customers globally. Whether workloads are fully in the cloud or transitioning to hybrid or multi-cloud deployments, the guidance helps design workloads to meet regulatory requirements and diverse risk perspectives.
- "The guidance might not address the unique challenges of every organization. It provides a foundation that addresses many of the primary regulatory requirements of FS organizations."
- A primary challenge is aligning cloud deployments with on-premises environments, especially for consistent approaches to security, reliability, and resilience. Cloud services create opportunities to rethink architecture to reduce management overhead, optimize cost, enhance security, and improve reliability and resilience.

### Structure of the perspective

One page per pillar, each with principles and recommendations specific to FS workloads: Operational excellence, Security, Reliability, Cost optimization, Performance optimization.

## Options / Props

| Pillar | Page in this category |
|--------|-----------------------|
| Operational excellence | [fsi-operational-excellence.md](./fsi-operational-excellence.md) |
| Security | [fsi-security.md](./fsi-security.md) |
| Reliability | [fsi-reliability.md](./fsi-reliability.md) |
| Cost optimization | [fsi-cost-optimization.md](./fsi-cost-optimization.md) |
| Performance optimization | [fsi-performance-optimization.md](./fsi-performance-optimization.md) |

## Notes

- The table in Options / Props lists the pages of this category that correspond to the pillar pages the source links.
- Regulatory and compliance product details belong to `gcp-security-compliance`.
- Source: https://docs.cloud.google.com/architecture/framework/perspectives/fsi (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [fsi-operational-excellence.md](./fsi-operational-excellence.md)
- [fsi-security.md](./fsi-security.md)
- [fsi-reliability.md](./fsi-reliability.md)
