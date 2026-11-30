---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns-and-practices/tiered-hybrid-pattern
---

# Tiered hybrid pattern

Deploy existing frontend application components to the public cloud while keeping backend components in the private (on-premises) computing environment, shifting workloads to the cloud before a complete transition. Includes advantages and best practices for reducing complexity and for individual workload architectures.

## Signature / Usage

### Frontend versus backend

- Frontend components are directly exposed to end users or devices, so they are often performance sensitive. Software updates are frequent. They rely on backends to store and manage data (and possibly business logic and user input processing), so they are often stateless or manage only limited data volumes. Key factors: application performance, response speed, browser compatibility.
- Backend components usually focus on storing and managing data (business logic may be included). Releases are less frequent than for frontends. Challenges: handling a large volume of requests; handling a large volume of data; securing data; maintaining current and updated data across all system replicas.
- The three-tier web app (a popular implementation, for example for ecommerce sites) has: web frontend and presentation tier; application tier; data access or backend tier. Each tier operates independently but they are closely linked.
- Putting the layers into containers separates their technical needs (for example scaling), helps migrate them in phases, and lets you deploy them on platform-agnostic cloud services portable across environments with automated management and scaling, such as Cloud Run or GKE. Google Cloud managed databases like Cloud SQL can provide the backend as the database layer. The implementation and component definitions vary depending on whether tiers are separate systems or combined.

### The pattern

- Deploy existing frontend components to the public cloud; keep existing backend components in the private computing environment. Depending on scale and design, migrate frontend components case by case.
- It lets you shift some workloads and components to the cloud before making a complete transition; consider the cost, time and risk of such a migration, and evaluate whether parts of the application should be refactored or moved as scale, performance and reliability demands grow.
- Client requests go to the frontend hosted in Google Cloud, which sends data back to the on-premises environment hosting the backend (ideally through an API gateway).
- Cloud benefits for the frontend: reachable over Google Cloud, a multi-regional and globally optimized user experience using global load balancing, autoscaling that responds to demand without over provisioning, and DDoS protection through Google Cloud Armor.
- Over time, consider moving backend components to the cloud. If you expect heavy traffic, cloud-managed services might save engineering effort; consider this "unless constraints or requirements mandate hosting backend application components on-premises" (for example regulatory restrictions on backend data probably require keeping it on-premises). Where applicable and compliant, Sensitive Data Protection capabilities such as de-identification techniques can help move such data when necessary.
- In some scenarios Google Distributed Cloud can be used: it runs GKE clusters on dedicated hardware provided and maintained by Google, separate from Google Cloud data centers. Know its limitations compared with a conventional cloud-based GKE zone to be sure it meets current and future requirements.
- Reverse application: deploy backends in the cloud while keeping frontends in private environments. Less common; best applied with a heavyweight, monolithic frontend, where extracting backend functionality iteratively and deploying new backends in the cloud may be easier. Apigee hybrid helps as a platform for building and managing API proxies in a hybrid deployment model.

### Advantages

- Focusing on frontends first: frontends depend on backends (and occasionally other frontends), backends don't depend on frontends, so isolating and migrating frontends is less complex. Frontends are often stateless or don't manage data, so they are less challenging to migrate, and can be optimized for a stateless architecture during migration.
- Many frontends change frequently; running them in the public cloud simplifies CI/CD setup for efficient, automated updates.
- Performance-sensitive frontends with varying traffic benefit from load balancing, multi-regional deployments, Cloud CDN caching, serverless and autoscaling (ideally with stateless architecture).
- Microservices with containers on a cloud-managed platform like GKE enable architectures such as microfrontend, which extends microservices to the frontend; common when multiple teams collaborate on one application. Advantages: independent microservice modules for development, testing and deployment; individual teams can select their preferred technologies and code; rapid development and deployment cycles without affecting other frontend components.
- Frontends (user interfaces, APIs, or IoT data ingestion) can benefit from services like Firebase, Pub/Sub, Apigee, Cloud CDN, App Engine or Cloud Run.
- Cloud-managed API proxies help to: decouple the app-facing API from backend services like microservices; shield apps from backend code changes; support existing API-driven frontend architectures like backend for frontend (BFF) and microfrontend; expose APIs on Google Cloud or other environments by implementing API proxies on Apigee.

### Best practices to reduce complexity

- Based on the assessment of communication models, select the most efficient and effective communication solution. Design for high availability, low latency and appropriate throughput. Communication should be fine-grained and controlled; ideally expose components using secure APIs (see gated egress).
- To minimize latency between environments, select a Google Cloud region geographically close to the private environment hosting the backend (see Best practices for Compute Engine regions selection).
- Minimize high dependencies between systems in different environments, particularly synchronous communication; they can slow performance, decrease availability and incur additional outbound data transfer charges.
- Inbound traffic from on-premises into Google Cloud may exceed outbound traffic, but still know the anticipated outbound data transfer volume. If you plan long-term use with high outbound volumes, consider Cloud Interconnect (can optimize performance and might reduce outbound transfer charges for traffic that meets certain conditions).
- Encrypt all communications in transit. If encryption is required at the connectivity layer, you can use VPN tunnels, HA VPN over Cloud Interconnect, and MACsec for Cloud Interconnect.
- To overcome inconsistencies in protocols, APIs and authentication mechanisms across diverse backends, "where applicable" deploy an API gateway or proxy as a unifying facade, acting as a centralized control point that: implements additional security measures; shields client apps and services from backend code changes; facilitates audit trails for communication between cross-environment applications and decoupled components; acts as an intermediate communication layer between legacy and modernized services. Apigee and Apigee hybrid host and manage enterprise-grade and hybrid gateways across on-premises, edge, other clouds and Google Cloud.
- Use Cloud Load Balancing with hybrid connectivity to extend load balancing benefits to services on the on-premises compute environment; it enables phased workload migrations with minimal or no service disruption (see hybrid connectivity network endpoint groups).
- Sometimes an API gateway or proxy together with an Application Load Balancer is a more robust solution to manage, secure and distribute API traffic at scale. It lets you: provide high-performing APIs with Apigee and Cloud CDN (reduce latency, host APIs globally, increase availability for peak seasons); implement advanced traffic management; use Cloud Armor as DDoS protection and network security for APIs; manage load balancing across gateways in multiple regions.
- Use API management and service mesh to secure and control service communication and exposure in a microservices architecture: Cloud Service Mesh for service-to-service communication that maintains quality of service (managing authentication, authorization and encryption between services); an API management platform like Apigee to let the organization and external entities consume services as APIs.
- Establish common identity between environments so systems can authenticate securely across environment boundaries.
- Deploy CI/CD and configuration management systems in the public cloud (see the mirrored networking pattern). Use consistent tooling and CI/CD pipelines across environments for operational efficiency.

### Best practices for individual workload and application architectures

- Although the focus is frontends, stay aware of the need to modernize backends; if backend development is substantially slower than frontend, the difference adds complexity.
- Treating APIs as backend interfaces streamlines integrations, frontend development and service interactions, and hides backend complexity; Apigee facilitates API gateway/proxy development and management for hybrid and multicloud deployments.
- Choose the rendering approach for the frontend web application based on content (static versus dynamic), SEO performance and page loading speed expectations.
- For content-driven web applications, options include monolithic, serverless, event-based and microservice architectures; assess them against current and future requirements (see the comparison and key considerations pages for content-driven web backends).
- With a microservices architecture, use containerized applications with Kubernetes as the common runtime layer, either:
  - Across both environments (Google Cloud and on-premises): gives flexibility to modernize workloads and migrate at different times; helps when a workload depends heavily on another and can't be migrated individually, or to use hybrid workload portability to use the best resources in each environment. GKE can be a key enabling technology (see GKE hybrid environment).
  - In a Google Cloud environment for migrated and modernized components: use when legacy backends on-premises lack containerization support or require significant time and resources to modernize in the short term. See Introduction to microservices.
- Combine data storage technologies depending on web application needs; Cloud SQL for structured data and Cloud Storage for media files is a common approach, but the choice depends heavily on the use case.

## Notes

- The patterns for connecting the tiers are in the secure networking category (gated egress, mirrored pattern); API Gateway is covered by `gcp-api-management` and Apigee by `gcp-apigee` (API proxies and policies) and `gcp-apigee-ops` (provisioning, networking and Apigee hybrid), Cloud Run / GKE / Cloud SQL / Cloud Load Balancing by `gcp-run` / `gcp-gke` / `gcp-databases-relational` / `gcp-load-balancing`.
- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns-and-practices/tiered-hybrid-pattern (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [distributed-patterns.md](./distributed-patterns.md)
- [partitioned-multicloud-pattern.md](./partitioned-multicloud-pattern.md)
