---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns/adopt
---

# Hybrid and multicloud adoption approaches

Common and proven approaches for migrating workloads to the cloud in a hybrid or multicloud strategy: cloud first, migration and modernization types, and mixing approaches per workload. "Migrate your workload to the cloud" here means hybrid and multicloud scenarios, not a complete cloud migration.

## Signature / Usage

### Cloud first

- Deploy new workloads to the public cloud while existing workloads stay where they are. Consider a classic deployment to a private computing environment only if a public cloud deployment is impossible for technical or organizational reasons.
- Advantages: forward looking; new workloads are deployed in a modernized fashion while avoiding (or minimizing) the hassles of migrating existing workloads.
- Disadvantages:
  - Possible missed opportunities for improving existing workloads; new workloads might be a fraction of the IT landscape with limited effect on expenses and performance, while migrating an existing workload could yield more substantial benefits or savings.
  - A strict cloud-first approach risks increasing overall complexity: redundancies, lower performance due to excessive cross-environment communication, or an environment poorly suited for the individual workload.
  - Industry regulations and data privacy laws can restrict migrating applications that hold sensitive data.
- Therefore, "you might be better off using a cloud-first approach only for selected workloads", concentrating on those that benefit most and also considering modernization of existing workloads.
- Common example: legacy applications and services holding critical data must be integrated with new data or applications. A hybrid architecture modernizes the legacy services with API interfaces so new cloud services and applications can consume them. A cloud API management platform like Apigee implements this with minimal application changes and adds security, analytics and scalability.

### Migration and modernization

- Hybrid multicloud and IT modernization are distinct concepts linked in a virtuous circle: the public cloud facilitates modernization, and modernizing helps you get more from the cloud.
- Goals of modernizing workloads: greater agility to adapt to changing requirements; reduced infrastructure and operations costs; increased reliability and resiliency to minimize risk.
- It might not be feasible to modernize every application in the migration process at once. Migration types can be combined as needed (see table).
- Consider the feasibility of the strategy from a cost and time perspective. Consider a phased approach: start with lift and shift or replatforming, then refactor or rearchitect. Lifting and shifting typically optimizes applications from an infrastructure perspective; once running in the cloud, it is easier to use and integrate cloud services, and they can still communicate with other environments over a hybrid network connection.
- Example: refactor or rearchitect a large monolithic VM-based application into independent microservices on Google Cloud managed container services like Google Kubernetes Engine (GKE) or Cloud Run. If an application's architecture or infrastructure isn't supported in the target cloud as it is, consider starting with replatforming, refactoring or rearchitecting to overcome the constraints where feasible.
- Modernization can require adopting Site Reliability Engineering (SRE) or DevOps principles, possibly extended to the private environment in a hybrid setup. Implementing SRE is "more of a transformation process than a technical challenge" and likely requires procedural and cultural changes; the first step is leadership buy-in.

### Mix and match migration approaches

- A key advantage of a hybrid and multicloud strategy is that you don't need to settle on one approach; decide per workload or application stack. Components of the same application stack need not follow the same approach. Example from the source:
  - The on-premises backend database replatformed from self-hosted MySQL to Cloud SQL.
  - The frontend virtual machines refactored to containers on GKE Autopilot (Google manages cluster configuration including nodes, scaling and security).
  - The on-premises hardware load balancer and WAF replaced with Cloud Load Balancing and Google Cloud Armor.
- The Rapid Migration Program shows how Google Cloud helps customers use best practices, lower risk, control costs and simplify the path to cloud success.

## Options / Props

| Migration type | Notes |
|----------------|-------|
| Rehost (lift and shift) | Choose it if the workloads have a relatively small number of dependencies on their environment; aren't considered worth refactoring, or refactoring before migration isn't feasible; or are based on third-party software. |
| Replatform (lift and optimize) | Listed as a migration type; example in the source: database replatformed from self-hosted MySQL to Cloud SQL. |
| Refactor (move and improve) | Consider it for workloads that have dependencies that must be untangled; rely on operating systems, hardware or database systems that can't be accommodated in the cloud; aren't making efficient use of compute or storage resources; or can't be deployed in an automated fashion without some effort. |
| Rearchitect (continue to modernize) | Listed as a migration type; example: monolithic VM-based application turned into microservices. |
| Rebuild (remove and replace, "rip and replace") | Consider it for workloads that no longer satisfy current requirements; can be incorporated with other applications providing similar capabilities without compromising business requirements; are based on third-party technology that has reached its end of life; or require third-party license fees that are no longer economical. |
| Repurchase | Listed as a migration type. |

## Notes

- Migration types are defined in Migrate to Google Cloud (https://docs.cloud.google.com/architecture/migration-to-gcp-getting-started#types_of_migrations); API Gateway belongs to `gcp-api-management` (planned) and Apigee to `gcp-apigee` (planned), Migrate to Google Cloud tooling to `gcp-hybrid-migration` (planned).
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns/adopt (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [strategy.md](./strategy.md)
- [drivers.md](./drivers.md)
