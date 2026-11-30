---
source: https://docs.cloud.google.com/architecture/hybrid-multicloud-secure-networking-patterns/handover-pattern
---

# Handover pattern

Uses Google Cloud-provided storage services to connect a private computing environment to projects in Google Cloud. It applies primarily to setups that follow the analytics hybrid and multicloud architecture pattern.

## Signature / Usage

### The pattern

- Workloads running in a private computing environment or in another cloud upload data to shared storage locations (in bulk or in smaller increments, depending on use case).
- Google Cloud-hosted workloads or other Google services (for example data analytics and AI services) consume data from the shared storage locations and process it in a streaming or batch fashion.

### Architecture

- Deploy workloads into an application VPC; they can include data processing, analytics and analytics-related frontend applications.
- To securely expose frontend applications to users, use Cloud Load Balancing or API Gateway.
- A set of Cloud Storage buckets or Pub/Sub queues receives uploads from the private computing environment and makes the data available to workloads in Google Cloud. IAM policies can restrict access to trusted workloads.
- Use VPC Service Controls to restrict access to services and minimize unwarranted data exfiltration risks from Google Cloud services.
- Communication with Cloud Storage buckets or Pub/Sub happens over public networks, or through private connectivity using VPN, Cloud Interconnect or Cross-Cloud Interconnect. The choice typically depends on expected traffic volume, whether the setup is temporary or permanent, and security and compliance requirements.

### Variation

- The design options of the gated ingress pattern that use Private Service Connect endpoints for Google APIs can also be applied: access to Cloud Storage, BigQuery and other Google Service APIs. This requires private IP addressing over a hybrid and multicloud network connection such as VPN, Cloud Interconnect and Cross-Cloud Interconnect.

### Best practices

- Lock down access to Cloud Storage buckets and Pub/Sub topics.
- When applicable, use cloud-first integrated data movement solutions (the Google Cloud suite of data movement solutions) designed to efficiently move, integrate and transform data.
- Assess factors that influence data transfer options such as cost, expected transfer time and security (see Evaluating your transfer options).
- To minimize latency and avoid high-volume data transfer over the public internet, consider Cloud Interconnect or Cross-Cloud Interconnect, including accessing Private Service Connect endpoints for Google APIs within your VPC.
- Use VPC Service Controls (service perimeters at project or VPC network level) to protect Google Cloud services and mitigate data exfiltration; perimeters can be extended to a hybrid environment over an authorized VPN or Cloud Interconnect.
- Communicate with publicly published data analytics workloads hosted on VM instances through an API gateway, a load balancer or a virtual network appliance, for added security and to avoid making the instances directly reachable from the internet.
- If internet access is required, Cloud NAT can be used in the same VPC to handle outbound traffic from the instances to the public internet.
- Review the general best practices.

## Notes

- The source links the analytics hybrid multicloud pattern at https://docs.cloud.google.com/architecture/hybrid-multicloud-patterns#analytics-hybrid-multicloud-patterns.
- Cloud Storage / Pub/Sub belong to `gcp-storage` / `gcp-messaging-workflows`; VPC Service Controls to `gcp-security`.
- Source: https://docs.cloud.google.com/architecture/hybrid-multicloud-secure-networking-patterns/handover-pattern (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [gated-ingress.md](./gated-ingress.md)
- [general-best-practices.md](./general-best-practices.md)
