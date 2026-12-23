---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns-and-practices/environment-hybrid-pattern
---

# Environment hybrid pattern

Keep the production environment of a workload in the existing data center and use the public cloud for development, testing or other environments. It relies on redundant deployment of the same applications across multiple computing environments to help increase capacity, agility and resiliency.

## Signature / Usage

### When running an application in the public cloud is hard

- Jurisdictional or regulatory constraints might require keeping data in a specific country.
- Third-party licensing terms might prevent operating certain software in a cloud environment.
- An application might require access to hardware devices available only locally.
- Consider all environments in the application lifecycle (development, testing, staging), not only production. Restrictions often apply to the production environment and its data and might not apply to environments that don't use actual data. Check with your compliance department or equivalent team.

### Why splitting environments is acceptable

Typical stages (processes differ per application):

- Development: creating a release candidate.
- Functional testing or user acceptance testing: verifying the release candidate meets functional requirements.
- Performance and reliability testing (load testing): verifying nonfunctional requirements.
- Staging or deployment testing: verifying that the deployment procedure works.
- Production: releasing new or updated applications.

Doing more than one stage in one environment is rarely practical, so each stage usually needs dedicated environments. A testing environment's primary purpose is functional tests; a staging environment's primary purpose is testing that deployment procedures work as intended. Functional testing should be complete by the time a release reaches staging, the last step before production.

Rules for the set of environments, "to the extent possible":

- All environments are functionally equivalent: architecture, APIs, and versions of operating systems and libraries are equivalent and systems behave the same, avoiding situations where "applications work in one environment but fail in another", or where defects aren't reproducible.
- Environments used for performance and reliability testing, staging and production are non-functionally equivalent: performance, scale, configuration, and the way they're operated and maintained are the same or differ only in insignificant ways; otherwise performance and staging tests are meaningless.
- It's generally fine if development and functional testing environments differ non-functionally from the others.

Example: test and development environments built on Google Cloud; a managed database such as Cloud SQL can be used for development and testing, with the same database engine and version as on-premises (functionally equivalent) or a new version later rolled out to production. Because the underlying infrastructure of the two environments isn't identical, this approach to performance load testing "isn't valid".

### Scenarios that fit well

- Achieve functional equivalence across all environments by relying on Kubernetes as a common runtime layer where applicable and feasible; GKE can be a key enabling technology.
  - Ensure workload portability and abstract away differences between environments. With a zero trust service mesh you can control and maintain the required communication separation between environments.
- Run development and functional testing environments in the public cloud (functionally equivalent to the rest, possibly different in nonfunctional aspects like performance).
- Run production, staging, and performance (load testing) and reliability testing environments in the private computing environment, ensuring functional and nonfunctional equivalence.

### Design considerations

- Business needs: each deployment and release strategy has pros and cons; base the choice on a thorough assessment of business needs and constraints.
- Environment differences: the cloud environment is for development and testing, and the final state is hosting the tested application on-premises (production). To avoid capabilities that work in the cloud but fail in production, the technical team must know the architectures and capabilities of both environments, including dependencies on other applications and hardware infrastructure (for example security systems that perform traffic inspection).
- Governance: use an approval and governance process to control what the company may develop in the cloud and what data it can use for testing, and to make sure development and test environments don't use cloud features that don't exist in the on-premises production environment.
- Success criteria: clear, predefined, measurable testing success criteria aligned with the organization's software quality assurance standards, applied to any application developed and tested.
- Redundancy: development and testing environments might not need production-level reliability, but still need redundant capabilities and the ability to test different failure scenarios, which might drive redundancy into their design.

### Advantages

- Start and stop environments automatically as needed, for example provision an entire environment for each commit or pull request, run tests, then turn it off. This reduces cost (stop inactive VM instances or provision only on demand) and speeds development and testing with ephemeral environments per pull request, also reducing maintenance overhead and build environment inconsistencies.
- Running these environments in the public cloud builds familiarity and confidence in the cloud and tools, which may help migrate other workloads, particularly if you explore workload portability with containers and Kubernetes (for example GKE across environments).

### Best practices

- Define application communication requirements including the optimal network and security design. Use the mirrored network pattern to prevent direct communications between systems from different environments. If communication across environments is required, it has to be in a controlled manner.
- Align the deployment and testing strategy with business objectives; this might involve rolling out changes without downtime or implementing features gradually to a specific environment or user group before wider release.
- For portability, use containers with Kubernetes (see GKE hybrid environment reference architecture).
- Establish a common tool chain across environments for deploying, configuring and operating workloads; Kubernetes gives this consistency.
- Keep CI/CD pipelines consistent across environments, and deploy exactly the same set of binaries, packages or containers everywhere.
- With Kubernetes, use a CI system such as Tekton to implement a deployment pipeline that deploys to clusters and works across environments.
- Incorporate security as an integral part of the DevOps process (DevSecOps) for continuous release of secure and reliable applications.
- Use the same tools for logging and monitoring across Google Cloud and existing environments; open source monitoring systems are an option.
- If different teams manage test and production workloads, separate tooling might be acceptable; the same tools with different view permissions can reduce training effort and complexity.
- For database, storage and messaging services in functional testing, use products that have a managed equivalent on Google Cloud, to decrease administrative effort.
- Encrypt all communications in transit; if required at the connectivity layer, options (depending on the hybrid connectivity solution) include VPN tunnels, HA VPN over Cloud Interconnect, and MACsec for Cloud Interconnect.

## Options / Props

### Google Cloud products compatible with common OSS products

| OSS product | Compatible with Google Cloud product |
|---|---|
| Apache HBase | Bigtable |
| Apache Beam | Dataflow |
| CDAP | Cloud Data Fusion |
| Apache Hadoop | Managed Service for Apache Spark |
| MySQL, PostgreSQL | Cloud SQL |
| Redis Cluster, Redis, Memcached | Memorystore |
| Network File System (NFS) | Filestore |
| JMS, Kafka | Pub/Sub |
| Kubernetes | GKE |

## Notes

- Managed Service for Apache Spark (formerly Dataproc).
- Source inconsistency: the source lists "JMS, Kafka" under "Compatible with Google Cloud product" as "Pub/Sub"; the Pub/Sub and Kafka comparison documentation (https://docs.cloud.google.com/pubsub/docs/choose-pubsub-kafka, retrieved 2026-11-30) states that moving Kafka workloads with minimal code changes calls for Managed Service for Apache Kafka, while moving to Pub/Sub means rewriting the applications. Do not treat Pub/Sub as a drop-in replacement for Kafka clients; use Managed Service for Apache Kafka when Kafka API compatibility is needed. Pub/Sub and Managed Service for Apache Kafka are covered by gcp-messaging-workflows.
- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns-and-practices/environment-hybrid-pattern (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [distributed-patterns.md](./distributed-patterns.md)
- [cloud-bursting-pattern.md](./cloud-bursting-pattern.md)
- [business-continuity-patterns.md](./business-continuity-patterns.md)
