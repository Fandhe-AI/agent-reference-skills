---
source: https://docs.cloud.google.com/architecture/framework/reliability/horizontal-scalability
---

# Take advantage of horizontal scalability

This principle in the reliability pillar provides recommendations to use horizontal scalability so workloads in Google Cloud can scale efficiently and maintain performance. It is relevant to the scoping focus area of reliability.

## Signature / Usage

### Principle overview

- Re-architect the system to a horizontal architecture: add more resources to accommodate growth in traffic or data, and remove them when not in use.
- Limits of vertical scaling (example: a MySQL primary database with critical data): usage growth needs more RAM and CPU until the host machine's memory limit is reached and it must be upgraded, possibly several times. VM sizes are not unlimited, so there is a point where no more resources can be added.
- Even with unlimited resources, a large VM can become a single point of failure: any problem with the primary database VM can cause error responses or a system-wide outage affecting all users. Avoid single points of failure, as described in Build highly available systems through resource redundancy.
- Vertical scaling tends to be more expensive; cost can increase exponentially as machines with greater compute power and memory are acquired.
- Horizontal scaling can cost less, and its potential is virtually unlimited in a system designed to scale.

### Use managed services

- Managed services remove the need to manually manage horizontal scaling.
- Compute Engine managed instance groups (MIGs) add or remove VMs to scale horizontally.
- For containerized applications, Cloud Run is a serverless platform that can automatically scale stateless containers based on incoming traffic.

### Promote modular design

- Modular components and clear interfaces help scale individual components as needed instead of the entire application.

### Implement a stateless design

- Design applications to be stateless, meaning no locally stored data, so instances can be added or removed without worrying about data consistency.

## Notes

- Moving from a single VM architecture to a horizontal multiple-machine architecture needs careful planning and the right tools.
- Promote modular design is detailed in the performance optimization pillar: https://docs.cloud.google.com/architecture/framework/performance-optimization/promote-modular-design
- Product how-to belongs to `gcp-compute` and `gcp-run`.
- Source: https://docs.cloud.google.com/architecture/framework/reliability/horizontal-scalability (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [reliability.md](./reliability.md)
- [build-highly-available-systems.md](./build-highly-available-systems.md)
