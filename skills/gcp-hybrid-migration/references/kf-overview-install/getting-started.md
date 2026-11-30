---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/getting-started
---

# Get started with Kf

With Kf (version 2.11 documentation), you can migrate your Cloud Foundry apps to Google Kubernetes Engine (GKE) or GKE Enterprise without changing your developer workflows. This page is the entry point: start with the quickstart, then read the concept pages.

## Signature / Usage

### Start with the quickstart

The source of this page says the quickstart installs Kf and deploys a simple test Cloud Foundry app; the quickstart itself runs on an existing Kf cluster and asks you to complete the Kf installation first, so install Kf ([install.md](./install.md)), then use the quickstart ([quickstart.md](./quickstart.md)). It introduces the basic steps you perform for most app deployments. Its central command is `kf push`:

```bash
kf push test-app
```

### Key concepts to read

- How Kf works: [kf-dependencies.md](./kf-dependencies.md) (Kf dependencies and architecture).
- Side-by-side comparison of Cloud Foundry and Kf components: "Compare Cloud Foundry and Kf services" (https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/compare-services).
- Service brokers with Kf: "Service brokers" (https://docs.cloud.google.com/migrate/kf/docs/2.11/concepts/about-service-brokers).
- Kf security design: [security-overview.md](./security-overview.md).

## Notes

- Snippet taken from https://docs.cloud.google.com/migrate/kf/docs/2.11/quickstart (the page itself has no code block).
- The source also links an introductory video with a brief demo of deploying a Cloud Foundry workload to Kf (https://www.youtube.com/watch?v=ZdCZFSfpE7o).
- Source inconsistency: the source says "Use the quickstart to install Kf and deploy a simple test Cloud Foundry app", while the quickstart (https://docs.cloud.google.com/migrate/kf/docs/2.11/quickstart) deploys the app "on an existing Kf cluster" after the Kf installation (see [quickstart.md](./quickstart.md)). The text states both and follows the quickstart.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/getting-started (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [quickstart.md](./quickstart.md)
- [install.md](./install.md)
- [kf-dependencies.md](./kf-dependencies.md)
- [security-overview.md](./security-overview.md)
