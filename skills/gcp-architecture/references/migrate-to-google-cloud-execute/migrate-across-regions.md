---
source: https://docs.cloud.google.com/architecture/migrate-across-regions
---

# Migrate across regions: Get started

Introduces a document series for preparing to migrate workloads and data across Google Cloud regions: designing reliable single-region environments, setting up security and compliance controls so workloads and data stay inside specific regions, and expanding to multiple regions. Useful if you are planning or evaluating such actions.

## Signature / Usage

### Series

- Get started (this document)
- Design resilient single-region environments on Google Cloud (https://docs.cloud.google.com/architecture/migrate-across-regions/design-resilient-single-region-environments)
- Architect your workloads (https://docs.cloud.google.com/architecture/migrate-across-regions/architect-workloads)
- Prepare data and batch workloads for the migration (https://docs.cloud.google.com/architecture/migrate-across-regions/prepare-data-and-batch-workloads)

The series assumes you have read "Migrate to Google Cloud: Get started" (https://docs.cloud.google.com/architecture/migration-to-gcp-getting-started), which describes the general migration framework used here. It is part of a larger set of migration content (https://docs.cloud.google.com/architecture/migrations).

### Architecting your environments for reliability

Designing Google Cloud environments involves architectural choices, including how to distribute resources across regions and zones. See "Design resilient single-region environments on Google Cloud".

### Preparing for and migrating across Google Cloud regions

- Preparation helps avoid issues during a cross-region migration and reduces the time and effort required.
- Reasons to prepare: you don't yet know whether a particular region is the best fit; your preferred-region requirements might change; you are considering a migration to a soon-to-be-opened region.
- The guidance also helps if you didn't plan ahead; you may then need additional effort to prepare infrastructure, workloads and data for the migration and for expansion to multiple regions.
- Related documents: "Design resilient single-region environments" and "Prepare data and batch workloads for migration across regions".

### Boundaries, security and compliance controls to keep workloads and data inside certain regions

- You might have to comply with security and regulatory requirements that workloads and data reside only in specific Google Cloud regions.
- You might need boundaries, controls and auditing to ensure locality, sovereignty, privacy and confidentiality on top of the guarantees Google Cloud offers (https://docs.cloud.google.com/security), for example regulations mandating that certain workloads and data never leave a specific region in a particular political, administrative or state entity.

### Minimizing the costs of single- and multi-region environments and of migrations across regions

As environments and footprint grow, consider mechanisms and processes to control and reduce costs: provision resources in specific regions, optimize network traffic patterns, streamline and automate processes, and automatically scale resources with demand. See "Migrate to Google Cloud: Minimize costs" (https://docs.cloud.google.com/architecture/migration-to-google-cloud-minimize-costs).

## Notes

- The source also points to an analysis of deployment archetypes for cloud applications: https://docs.cloud.google.com/architecture/deployment-archetypes.
- Source: https://docs.cloud.google.com/architecture/migrate-across-regions (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [migrate-across-regions-architect-workloads.md](./migrate-across-regions-architect-workloads.md)
