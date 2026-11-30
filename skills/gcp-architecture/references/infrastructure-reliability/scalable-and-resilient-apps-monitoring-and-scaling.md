---
source: https://docs.cloud.google.com/architecture/scalable-and-resilient-apps
---

# Patterns for scalable and resilient apps (monitoring, scaling profile, startup time)

Second part of the "Patterns for scalable and resilient apps" distillation: monitor infrastructure and apps (levels, health exposure, key metrics, SLOs, storing metrics), determine the scaling profile (cost vs user experience, baseline resources, autoscaling), and minimize startup time.

## Signature / Usage

### Monitor your infrastructure and apps

- Understand app behavior before deciding how to improve resilience and scalability. A comprehensive set of metrics and time series about performance and health helps discover issues before they cause an outage and diagnose outages. Metrics can also control autoscaling behavior.
- Cloud Monitoring is the integrated monitoring tool: it ingests events, metrics and metadata and provides dashboards and alerts. Most Google Cloud services send metrics automatically; many third-party sources are supported; it can be a backend for popular open source monitoring tools ("single pane of glass").

#### Monitor at all levels

- Infrastructure monitoring: baseline health and performance (CPU load, memory usage, bytes written to disk); in addition to the metrics collected automatically, Cloud Monitoring provides an agent that can be installed to collect more detailed information from Compute Engine VMs, including from third-party apps running on those machines.
- App monitoring: "We recommend that you capture app-level metrics" (for example how long a query or a related sequence of service calls takes). You define these metrics; they capture information built-in metrics cannot, reflect key workflows, and reveal problems low-level infrastructure metrics do not. "We also recommend using OpenTelemetry to capture your app-level metrics" (a single open standard for telemetry data).
- Service monitoring: for distributed and microservices apps, monitor the interactions between services to diagnose increased errors or latency between services. Cloud Service Mesh lets you manage, observe, measure and secure microservices on your chosen infrastructure, on and off Google Cloud.
- End-to-end monitoring (end-user monitoring): tests externally visible behavior the way a user sees it, checking whether a user can complete critical actions within defined thresholds; coarse-grained, can uncover errors or latency finer-grained monitoring might not, and reveals availability as perceived by the user.

#### Expose the health of your apps

- A highly available system needs a way to determine which parts are healthy so requests can be sent elsewhere; typically health checks pull data from an endpoint.
- Load balancers do health checking: when you create a load balancer associated with a group of VM instances you define a health check that determines whether instances continue to receive traffic. Load-balancer health checks can also autoheal groups of instances (unhealthy machines are re-created). On GKE with an ingress resource, GKE automatically creates appropriate health checks for the load balancer.
- Kubernetes has built-in liveness and readiness probes that help the orchestrator manage pods and requests; if your app is on Kubernetes, expose its health to these probes through appropriate endpoints.

#### Establish key metrics

- Key metrics vary by platform and work done. You are unlikely to find one metric that indicates whether to scale or whether a service is unhealthy; often a combination of factors does. Cloud Monitoring custom metrics help capture these conditions. The Google SRE book advocates four golden signals for a user-facing system: latency, traffic, errors and saturation.
- Consider tolerance for outliers: average or median can hide wide imbalances; consider the metric distribution; "the 99th percentile might be a more informative measure than the average".

#### Define service level objectives (SLOs)

- Use collected metrics to define SLOs, which specify a target level of performance or reliability and are a key pillar of SRE practices. Service monitoring defines SLOs based on Cloud Monitoring metrics; create alerting policies on SLOs to know whether you are in danger of violating one.

#### Store the metrics

- Cloud Monitoring retains your metrics for several weeks, which suits real-time health checks and recent investigations. Longer-term storage supports a data-driven approach to refining architecture: identify bottlenecks and interdependencies after outages, create and validate meaningful tests, and validate that the app supports business goals in key periods (for example how it scaled during high-traffic promotions over quarters or years). See the Cloud Monitoring metric export solution: https://docs.cloud.google.com/architecture/monitoring-metric-export

### Determine scaling profile

- The goal: meet user experience and performance goals without over-provisioning. A scaling profile maintains a baseline level of resources and uses autoscaling to respond to demand.
- Balance cost and user experience: decide the minimum acceptable performance and potentially a ceiling; thresholds vary by app and by component. A consumer-facing web or mobile app might have strict latency goals (small delays can negatively affect user perception, conversions and signups), so the higher cost of more web servers might be justified. For a non-business-critical internal app where users tolerate small delays, the scaling profile can be less aggressive and keeping costs low might matter more.
- Set baseline resources: Compute Engine VMs or GKE clusters typically take time to scale up (new nodes must be created and initialized), so a minimum set of resources might need to be maintained even with no traffic, depending on app type and traffic profile. Serverless technologies (App Engine, Cloud Run functions, Cloud Run) are designed to scale to zero and to start up and scale quickly even on a cold start.
- Configure autoscaling: scale when certain metrics are exceeded or conditions met (for example add machines when request latencies to the web tier exceed a value). Serverless services (Cloud Run, Cloud Run functions, App Engine) scale quickly and offer options to limit or influence autoscaling, but much of the behavior is hidden from the operator. Compute Engine and GKE offer more control: with Compute Engine you can scale on various inputs including Cloud Monitoring custom metrics and load-balancer serving capacity, set minimum and maximum limits, and define an autoscaling policy with multiple signals; with GKE configure the cluster autoscaler to add or remove nodes based on workload or pod metrics, or on metrics external to the cluster. "We recommend that you configure autoscaling behavior based on key app metrics, on your cost profile, and on your defined minimum required level of resources."

### Minimize startup time

- Scaling must be quick enough to handle increasing load, especially when adding compute or serving capacity.
- Use pre-baked images: startup scripts can configure new instances, but a more efficient way is a custom image (a boot disk set up with app-specific software and configuration). Instance templates combine boot disk image, machine type and other instance properties and create individual VMs or a managed instance group. Custom images and templates increase deployment speed but can increase maintenance costs because images might need more frequent updates (see "balancing image configuration and deployment speed" in the DR building blocks page).
- Containerize your app: a container is a lightweight, standalone, executable package with everything needed to run the app; containerized apps are more portable, easier to deploy and maintain at scale than VMs, and typically fast to start. Services: Cloud Run (serverless, stateless containers); App Engine Flexible environment (managed PaaS); GKE (managed Kubernetes); containers on Compute Engine when you need complete control over the container environment.
- Optimize your app for fast startup: find and eliminate bottlenecks by profiling critical sections invoked at startup; reduce initial startup time with techniques like lazy initialization, particularly of expensive resources; minimize dependencies that might need loading at startup.

## Options / Props

### Monitoring levels

| Level | What it captures |
| --- | --- |
| Infrastructure | CPU load, memory usage, bytes written to disk; agent for VM detail |
| App | App-level metrics you define (query time, service-call sequence); OpenTelemetry recommended |
| Service | Interactions between services (errors, latency); Cloud Service Mesh |
| End-to-end | Externally visible behavior as a user sees it |

### Autoscaling control by platform

| Platform | Control named |
| --- | --- |
| Cloud Run, Cloud Run functions, App Engine | Options to limit or influence autoscaling; behavior largely hidden |
| Compute Engine | Scale on Cloud Monitoring custom metrics and load-balancer serving capacity; min / max limits; multi-signal policy |
| GKE | Cluster autoscaler based on workload or pod metrics or external metrics |

### Container hosting options

| Service | Described as |
| --- | --- |
| Cloud Run | Serverless, managed compute platform for stateless containers |
| App Engine Flexible | Hosts containers in a managed PaaS |
| GKE | Managed Kubernetes environment |
| Compute Engine | Containers with complete control over the container environment |

## Notes

- Source inconsistency: the source says "Load-balancer health checks can also be used to autoheal groups of instances such that unhealthy machines are re-created"; the Compute Engine instance groups documentation (https://docs.cloud.google.com/compute/docs/instance-groups, retrieved 2026-11-30) states that a load-balancing health check decides which instances receive traffic, while autohealing is a separate autohealing policy on the managed instance group whose health check makes the group recreate VMs that become unhealthy, and that the two roles typically use different health checks. A load balancer alone does not recreate VMs; configure an autohealing policy on the MIG. Compute Engine is covered by gcp-compute.
- Source inconsistency: the source says "configure the cluster autoscaler to add or remove nodes based on workload or pod metrics, or on metrics external to the cluster"; the GKE cluster autoscaler documentation (https://docs.cloud.google.com/kubernetes-engine/docs/concepts/cluster-autoscaler, retrieved 2026-11-30) states that the cluster autoscaler resizes node pools from Pod resource requests, not from actual utilization. Scaling the number of Pods on workload, custom or external metrics is the role of the Horizontal Pod Autoscaler (https://docs.cloud.google.com/kubernetes-engine/docs/concepts/horizontalpodautoscaler); the cluster autoscaler then sizes the node pools for the resource requests of those Pods. GKE autoscaling is covered by gcp-gke.
- Source inconsistency: the source says "GKE automatically creates appropriate health checks for the load balancer" for an ingress resource, and that Kubernetes has readiness probes; the GKE Ingress documentation (https://docs.cloud.google.com/kubernetes-engine/docs/concepts/ingress, retrieved 2026-11-30) states that Pods must exist at Ingress creation for `readinessProbes` to become health checks (scaled to 0 uses the default) and that later `readinessProbe` changes have no effect. Create the Ingress after the Pods exist and do not expect later readinessProbe changes to update the load balancer health check. GKE Ingress is covered by gcp-gke.
- Source: https://docs.cloud.google.com/architecture/scalable-and-resilient-apps (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source inconsistency: the source says "Cloud Monitoring provides an agent" to collect more detailed information from Compute Engine VMs; the Cloud Operations deprecations documentation (https://docs.cloud.google.com/stackdriver/docs/deprecations, retrieved 2026-11-30) lists the end of support of the legacy Monitoring and Logging agents (two dates, September 28, 2026 and September 28, 2027, are given without labels) and says the Ops Agent replaces them. Do not install the legacy Monitoring agent for new work; use the Ops Agent. The Ops Agent is covered by gcp-observability.
- Source inconsistency: the source says "Cloud Monitoring retains your metrics for several weeks"; the Cloud Monitoring documentation (https://docs.cloud.google.com/monitoring/api/v3/latency-n-retention, retrieved 2026-11-30) states that retention depends on the metric type and points to the data retention policy in Quotas and limits, without giving periods on that page. Do not assume one retention period for all metrics; check the policy for the metric types you rely on and export data that must be kept longer. Cloud Monitoring is covered by gcp-observability.
- Second of three pages distilled from this source page (sections "Monitor your infrastructure and apps", "Determine scaling profile", "Minimize startup time").
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Product-level setup belongs to gcp-observability (Cloud Monitoring, OpenTelemetry, SLOs), gcp-compute, gcp-gke and gcp-run.

## Related

- [scalable-and-resilient-apps.md](./scalable-and-resilient-apps.md)
- [scalable-and-resilient-apps-architecture-and-culture.md](./scalable-and-resilient-apps-architecture-and-culture.md)
- [infra-reliability-guide-traffic-load.md](./infra-reliability-guide-traffic-load.md)
