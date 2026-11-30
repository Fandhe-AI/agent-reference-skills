---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns
---

# Build hybrid and multicloud architectures

First of three documents on planning and architecting hybrid and multicloud environments with Google Cloud. It looks at the opportunities and considerations from a business and technology point of view, defines the terms hybrid cloud and multicloud, and introduces the document set.

## Signature / Usage

### Document set

- Build hybrid and multicloud architectures: planning a strategy for architecting a hybrid and multicloud setup with Google Cloud (this article).
- Hybrid and multicloud architecture patterns: common architecture patterns to adopt as part of a hybrid and multicloud strategy.
- Hybrid and multicloud secure networking architecture patterns: hybrid and multicloud networking architecture patterns from a networking perspective.
- Each article can be read independently, but "for the most benefit, we recommend reading them in sequence before making an architectural decision."

### Why a hybrid strategy

- Market demands raise requirements and expectations on enterprise IT: dynamic scale, increased performance for optimized user experience, and security. Many enterprise-level companies find it challenging to meet them using only traditional infrastructure and processes.
- IT departments are under pressure to improve cost effectiveness, which makes additional capital investment in data centers and equipment hard to justify.
- A hybrid cloud strategy that uses public cloud capabilities extends the capacity and capabilities of computing platforms without up-front capital investment costs.
- Adding one or more public cloud solutions, like Google Cloud, to existing infrastructure preserves existing investments and avoids committing to a single cloud vendor.
- A hybrid strategy lets you modernize applications and processes incrementally as resources permit.

### Overview of hybrid cloud and multicloud (terminology)

- Hybrid cloud: an architecture in which workloads are deployed across multiple computing environments, one based in the public cloud and at least one being private (for example an on-premises data center or a colocation facility).
- Multicloud: an architecture that combines at least two public CSPs. Sometimes it also includes a private computing environment (which might include a private cloud component); that arrangement is called a hybrid and multicloud architecture.
- The terms are sometimes used inconsistently because each hybrid cloud strategy must be adapted to the enterprise's own workloads, infrastructure and processes.
- The source's diagram shows the three architectures discussed in the series: hybrid, multicloud, and a mix of hybrid and multicloud.
- "Hybrid and multicloud" refers to any combination of the three architectures (hybrid, multicloud, mix of both); where possible the series is specific about which one it means.

## Notes

- The guide does not discuss multicloud architectures that use SaaS products (such as CRM systems or email) alongside a cloud service provider (CSP).
- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [hybrid-multicloud-patterns-and-practices.md](./hybrid-multicloud-patterns-and-practices.md)
- [drivers.md](./drivers.md)
- [strategy.md](./strategy.md)
- [adopt.md](./adopt.md)
