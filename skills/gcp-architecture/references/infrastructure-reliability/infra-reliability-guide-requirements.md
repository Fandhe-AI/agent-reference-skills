---
source: https://docs.cloud.google.com/architecture/infra-reliability-guide/requirements
---

# Assess reliability requirements for cloud workloads

Guidelines for defining the reliability requirements of workloads deployed in Google Cloud: workload-specific requirements, critical periods, trade-offs with other non-functional requirements, and periodic reassessment.

## Signature / Usage

### Determine workload-specific requirements

- Define measurable service level objectives (SLOs) for each workload.
- For stateful workloads that must recover from outages, also define a recovery time objective (RTO) for maximum acceptable downtime and a recovery point objective (RPO) for maximum acceptable data loss.
- Requirements depend on the nature of the service or process. Examples: an application providing ATM services for a bank might need 5-nines availability; a website supporting an online trading platform might need 5-nines availability and a fast response time; a batch process writing banking transactions to an accounting ledger at the end of every day might have a data-freshness target of eight hours.
- Components or operations within an application can have varying requirements (for example an order-processing application might need higher availability and fault tolerance for operations that write to the orders database than for read requests).
- Assessing requirements granularly helps focus spending and effort on the workloads critical for the business.

### Identify critical periods

- Some periods are more business-critical, often when the application has peak load. Identify them, plan adequate capacity, and test against peak-load conditions. To avoid outages in peak periods, use operational practices such as freezing the production code.
- Examples of seasonal spikes: inventory module of a financial accounting application on days of monthly, quarterly or annual inventory audits; ecommerce during peak shopping seasons or promotional events; a university admissions database with high write volume in certain months; an online tax-filing service in the tax-filing season; an online trading platform that might need 5-nines availability and fast response only during trading hours (for example 8 AM to 5 PM, Monday to Friday).

### Consider other non-functional requirements

- Security, performance, cost and operational efficiency can involve trade-offs with reliability; consider dependencies and trade-offs.
- Cost optimization: organizations might impose quotas for certain cloud resources (for example compute cores to reduce third-party software license cost, data stored, cross-region network traffic). Consider the effect of these constraints on the options for reliable infrastructure.
- Data residency: to meet regulatory requirements an application might need to store and process data in specific countries even if it serves users globally; consider this when deciding regions and zones.
- Decisions made for other requirements can improve reliability: deployment automation (IaC and CI/CD pipelines improve operational efficiency and reliability); security controls (for example Google Cloud Armor security policies help keep the application available during denial of service (DoS) attacks); content caching (caching in the load balancer configuration gives faster access and higher availability, since users can access cached content even when origin servers are down).

### Reassess requirements periodically

- Reassess periodically to align with current business goals and priorities.
- Example: an application deployed in two zones within a region behind a regional load balancer provides a standard availability level; if the organization launches a premium service with higher availability, the application might need to be deployed to multiple regions with a global load balancer and Cloud CDN enabled.
- Reassess after an outage: outages might expose mismatched expectations. One team might consider a 45-minute outage once a year (99.99% annual availability) acceptable, while another expects a maximum downtime of 4.32 minutes per month (99.99% monthly availability). Adjust the architecture to the modified or clarified requirements.

## Options / Props

### Requirement examples

| Workload | Requirement given |
| --- | --- |
| Bank ATM services | 5-nines availability |
| Online trading website | 5-nines availability and fast response time (only during trading hours in the later example) |
| Daily ledger batch process | Data-freshness target of eight hours |

### Availability measurement window

| Interpretation of 99.99% | Maximum downtime in the source's example |
| --- | --- |
| Annual availability | 45-minute outage once a year considered acceptable by one team |
| Monthly availability | 4.32 minutes per month expected by another team |

## Notes

- Source: https://docs.cloud.google.com/architecture/infra-reliability-guide/requirements (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- The tables in Options / Props summarize the source's prose; the source has no such tables.

## Related

- [infra-reliability-guide.md](./infra-reliability-guide.md)
- [infra-reliability-guide-design.md](./infra-reliability-guide-design.md)
- [infra-reliability-guide-traffic-load.md](./infra-reliability-guide-traffic-load.md)
