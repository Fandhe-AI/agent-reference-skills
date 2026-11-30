---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-secure-networking-patterns
---

# Hybrid and multicloud secure networking architecture patterns

Third of three documents. It covers common secure network architecture patterns for hybrid and multicloud architectures, the scenarios they suit, and best practices for implementing them with Google Cloud.

## Signature / Usage

### Document set

- Build hybrid and multicloud architectures: planning a strategy for a hybrid and multicloud setup with Google Cloud.
- Hybrid and multicloud architecture patterns: common architecture patterns to adopt as part of the strategy.
- Hybrid and multicloud secure networking architecture patterns: networking patterns from a networking perspective (this document).

### Positioning

- Connecting private computing environments to Google Cloud securely and reliably is essential for any successful hybrid and multicloud architecture.
- The hybrid networking connectivity and cloud networking architecture pattern you choose must meet the unique requirements of your enterprise workloads and suit the architecture patterns you intend to apply. Each design may need tailoring, but common patterns serve as a blueprint.
- "The networking architecture patterns in this document shouldn't be considered alternatives to the landing zone design in Google Cloud." Design and deploy the selected patterns as part of the overall landing zone design, which spans: identities, resource management, security, networking, monitoring.
- Different applications can use different networking patterns incorporated in a landing zone architecture. In a multicloud setup, maintain the consistency of the landing zone design across all environments.

## Options / Props

| Page in this series | File |
|---------------------|------|
| Design considerations | [design-considerations.md](./design-considerations.md) |
| Mirrored pattern | [mirrored-pattern.md](./mirrored-pattern.md) |
| Meshed pattern | [meshed-pattern.md](./meshed-pattern.md) |
| Gated patterns (overview) | [gated-patterns.md](./gated-patterns.md) |
| Gated egress | [gated-egress.md](./gated-egress.md) |
| Gated ingress | [gated-ingress.md](./gated-ingress.md) |
| Gated egress and ingress | [gated-egress-ingress.md](./gated-egress-ingress.md) |
| Handover | [handover-pattern.md](./handover-pattern.md) |
| General best practices | [general-best-practices.md](./general-best-practices.md) |

## Notes

- The source's page list also names an "Architecture patterns" index page (https://docs.cloud.google.com/architecture/hybrid-multicloud-secure-networking-patterns/architecture-patterns); it is not part of this category's sources.
- Landing zone pages and VPC design are in other categories of this skill; the networking products themselves belong to `gcp-networking`.
- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-secure-networking-patterns (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [design-considerations.md](./design-considerations.md)
- [general-best-practices.md](./general-best-practices.md)
