---
source: https://docs.cloud.google.com/architecture/infra-reliability-guide
---

# Google Cloud infrastructure reliability guide (overview)

Overview of the infrastructure reliability guide: what reliability and availability mean, example reliability indicators by workload type, and the factors that affect the reliability of an application deployed in Google Cloud. The guide has five further parts (building blocks, requirements, design, traffic and load, manage and monitor).

## Signature / Usage

### Guide structure

- Overview of reliability (this page).
- Building blocks of reliability in Google Cloud (zones, regions, location-scoped resources and the availability levels they provide).
- Assess reliability requirements for cloud workloads.
- Design reliable infrastructure in Google Cloud.
- Manage traffic and load for your workloads in Google Cloud.
- Manage and monitor your Google Cloud infrastructure.

### Overview of reliability

- "An application or workload is reliable when it meets your service level objectives (SLOs) for availability, fault tolerance, and resilience to failures and outages."
- Availability (or uptime) is the percentage of time that an application is usable. Example: with a 99.99% availability target, total downtime must not exceed 4.32 minutes in a 30-day month.
- Availability can also be measured as the proportion of requests served successfully in a period. Example: with a 99.99% target, at most 10 requests can fail for every 100,000 requests.
- Availability is often expressed as the number of nines (99.99% = "4 nines").

### Reliability indicators by purpose

Depending on the purpose of the application, you might define different service level indicators (SLIs):

- Applications that serve content: availability, latency and throughput (can the application respond, how long it takes, how many requests it can process successfully in a period).
- Databases and storage systems: latency, throughput, availability and durability (how well data is protected against loss or corruption).
- Big data and analytics workloads such as data processing pipelines: consistent pipeline performance (throughput and latency) to ensure freshness of data products; indicates how much data can be processed and how long it takes from ingestion to processing.
- Most applications: data correctness is an essential reliability indicator.

### Factors that affect application reliability

- The internal design of the application.
- The secondary applications or components it depends on. In the source's dependency diagram, both the application and the secondary components depend on Google Cloud infrastructure, and both the application and the infrastructure depend on DevOps processes and tools.
- Google Cloud infrastructure resources (compute, networking, storage, databases, security) and how the application uses them.
- Infrastructure capacity you provision, and how the capacity scales.
- The DevOps processes and tools used to build, deploy and maintain the application, its dependencies and the Google Cloud infrastructure.
- The focus of this guide is the reliability of the Google Cloud infrastructure.

## Options / Props

### Availability examples

| Target | Example given in the source |
| --- | --- |
| 99.99% (4 nines) | Downtime must not exceed 4.32 minutes in a 30-day month |
| 99.99% (request-based) | Not more than ten failed requests per 100,000 requests |

## Notes

- Source: https://docs.cloud.google.com/architecture/infra-reliability-guide (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- The source notes that DR planning is related to reliability and essential for business continuity, and points to the Disaster recovery planning guide: https://docs.cloud.google.com/architecture/dr-scenarios-planning-guide (see the disaster-recovery-planning category in this skill).
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- The source points to release notes for changes to this guide: https://docs.cloud.google.com/architecture/release-notes

## Related

- [infra-reliability-guide-building-blocks.md](./infra-reliability-guide-building-blocks.md)
- [infra-reliability-guide-requirements.md](./infra-reliability-guide-requirements.md)
- [infra-reliability-guide-design.md](./infra-reliability-guide-design.md)
- [infra-reliability-guide-traffic-load.md](./infra-reliability-guide-traffic-load.md)
- [infra-reliability-guide-manage-and-monitor.md](./infra-reliability-guide-manage-and-monitor.md)
