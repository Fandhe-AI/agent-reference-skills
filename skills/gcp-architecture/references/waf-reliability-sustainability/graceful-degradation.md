---
source: https://docs.cloud.google.com/architecture/framework/reliability/graceful-degradation
---

# Design for graceful degradation

This principle in the reliability pillar provides recommendations to design Google Cloud workloads to fail gracefully. It is relevant to the response focus area of reliability.

## Signature / Usage

### Principle overview

- Graceful degradation is a design approach where a system under high load "continues to function, possibly with reduced performance or accuracy". It ensures continued availability and prevents complete failure, even if the system's work isn't optimal. When load returns to a manageable level, the system resumes full functionality.
- Example from the source: during high load, Google Search prioritizes results from higher-ranked web pages, potentially sacrificing some accuracy; when load decreases, Search recomputes the results.

### Implement throttling

- Ensure replicas can independently handle overloads and throttle incoming requests during high-traffic scenarios. This helps prevent cascading failures caused by shifts in excess traffic between zones.
- Use tools like Apigee to control the rate of API requests during high-traffic times; configure policy rules to reflect how you want to scale back requests.

### Drop excess requests early

- Configure systems to drop excess requests at the frontend layer to protect backend components. Dropping some requests prevents global failures and lets the system recover more gracefully.
- Some users might experience errors, but the impact of outages is minimized, in contrast to an approach like *circuit-breaking*, where all traffic is dropped during an overload.

### Handle partial errors and retries

- Build applications to handle partial errors and retries seamlessly, so as much traffic as possible is served during high-load scenarios.

### Test overload scenarios

- Regularly simulate overload conditions to validate that throttle and request-drop mechanisms work effectively and the system is prepared for real-world traffic surges.

### Monitor traffic spikes

- Use analytics and monitoring tools to predict and respond to traffic surges before they escalate into overloads. Early detection and response help maintain service availability during high-demand periods.

## Notes

- Source inconsistency: the source contrasts load shedding with circuit-breaking, "where all traffic is dropped during an overload" (emphasis removed). Circuit breakers in Google Cloud apply per backend service and cap traffic, not drop all of it: the Cloud Service Mesh documentation (https://docs.cloud.google.com/service-mesh/docs/service-routing/advanced-traffic-management, retrieved 2026-11-30) describes `circuitBreakers` as setting "upper limits on the volume of connections and requests per connection to a backend service." Requests beyond those limits are rejected; requests within them are still served, and other backend services are not affected. Circuit breaking and load shedding can be used together. Circuit breakers are covered by gcp-load-balancing and gcp-networking (Cloud Service Mesh service routing).
- Apigee is covered by `gcp-api-management` (planned).
- Apigee overview: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/what-apigee
- Source: https://docs.cloud.google.com/architecture/framework/reliability/graceful-degradation (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [reliability.md](./reliability.md)
- [horizontal-scalability.md](./horizontal-scalability.md)
- [perform-testing-for-recovery-from-failures.md](./perform-testing-for-recovery-from-failures.md)
