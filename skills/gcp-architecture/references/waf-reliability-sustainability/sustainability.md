---
source: https://docs.cloud.google.com/architecture/framework/sustainability
---

# Well-Architected Framework: Sustainability pillar

The sustainability pillar of the Google Cloud Well-Architected Framework provides recommendations to design, build, and manage workloads in Google Cloud that are energy-efficient and carbon-aware. The audience is decision-makers, architects, administrators, developers, and operators who design, build, deploy, and maintain workloads in Google Cloud.

## Signature / Usage

### Overview

- Architectural and operational decisions have a significant impact on the energy usage, water impact, and carbon footprint driven by workloads in the cloud. Every workload, from a small website to a large-scale ML model, consumes energy and contributes to carbon emissions and water resource intensity.
- Integrating sustainability into cloud architecture and design builds systems that are efficient, cost-effective, and environmentally sustainable. A sustainable architecture is resilient and optimized, creating a positive feedback loop of higher efficiency, lower cost, and lower environmental impact.

### Sustainable by design: holistic business outcomes

Sustainability isn't a trade-off against other core business objectives; sustainability practices help to accelerate them. Architecture choices that prioritize low-carbon resources and operations help build systems that are also faster, cheaper, and more secure. Such systems are considered *sustainable by design*, where optimizing for sustainability leads to overall positive outcomes for performance, cost, security, resilience, and user experience.

- **Performance optimization**: systems optimized for performance inherently use fewer resources. An application that completes a task faster needs compute for a shorter duration, so the hardware consumes fewer kWh. Specialized hardware (for example GPUs and TPUs), efficient algorithms, and maximized parallel processing improve performance and reduce the carbon footprint. Optimized performance also lowers latency and improves user experience; time and energy aren't wasted by resources waiting on inefficient processes.
- **Cost optimization**: cloud operational expenditure depends on resource usage, so continuously optimizing cost also reduces energy consumption and carbon emissions. Right-sizing VMs, aggressive autoscaling, archiving old data, and eliminating idle resources reduce resource usage and cloud costs, and also reduce the carbon footprint because the data centers consume less energy to run the workloads.
- **Security and resilience**: security and reliability are prerequisites for a sustainable cloud environment. A compromised system (for example affected by a denial of service (DoS) attack or an unauthorized data breach) can dramatically increase resource consumption through traffic spikes, runaway compute cycles for mitigation, and lengthy high-energy operations for forensic analysis, cleanup, and data restoration. Strong security measures can help prevent unnecessary spikes in resource usage, so that operations remain stable, predictable, and energy-efficient.
- **User experience**: systems that prioritize efficiency, performance, accessibility, and minimal use of data can reduce energy usage by end users. An application that loads a smaller model or processes less data reduces energy consumed by network devices and end-user devices, particularly benefiting users with limited bandwidth or older devices. Further, sustainable architecture helps to minimize planetary harm and demonstrates a commitment to socially responsible technology.

### Sustainability value of migrating to the cloud

- Migrating on-premises workloads can reduce energy usage and associated emissions by "1.4 to 2 times" compared to typical on-premises deployments.
- Cloud data centers are modern, custom-designed facilities built for high power usage effectiveness (PUE); older on-premises data centers often lack the scale to justify advanced cooling and power distribution systems.

### Shared responsibility and shared fate

- Google is responsible for the sustainability *of* Google Cloud: the energy efficiency and water stewardship of data centers, infrastructure, and core services (continuous investment in renewable energy, climate-conscious cooling, and hardware optimization).
- The customer is responsible for sustainability *in* the cloud: optimizing workloads to be energy efficient, for example right-sizing resources, using serverless services that scale to zero, and managing data lifecycles effectively.
- The source also advocates a shared fate model: a collaborative partnership between customer and Google to reduce the environmental footprint of the entire ecosystem.

### Use AI for business impact

- AI serves as a catalyst for sustainability by transforming vast datasets into actionable insights, enabling organizations to transition from reactive compliance to proactive optimization. The sustainability pillar includes guidance to design sustainable AI systems; a comprehensive sustainability strategy extends beyond the environmental impact of AI workloads and should include using AI to optimize operations and create business value, for example: operational efficiency (inventory management, supply chain optimization, intelligent energy management); transparency and risk (granular supply chain transparency, regulatory compliance, climate risk modeling); value and growth (new revenue streams in sustainable finance and recommerce).
- Google products and features named: Google Earth AI (planetary-scale geospatial data to analyze environmental changes and monitor supply chain impacts); WeatherNext (advanced weather forecasting and climate risk analytics); Geospatial insights with Google Earth (site selection, resource planning, operations); Google Maps routes optimization (logistics and delivery routes to reduce fuel consumption and transportation emissions).

### Collaborations with partners and customers

- The source describes a Google Cloud and TELUS partnership: migrating workloads to Google's carbon-neutral infrastructure and using data analytics to optimize operations, including smart-city technology that uses real-time data to reduce traffic congestion and carbon emissions across municipalities in Canada.

### Evaluate workloads using an agent skill

The pillar page lets AI agents evaluate workloads against this pillar with the `google-cloud-waf-sustainability` skill from the Google Agent Skills repository on GitHub. Install and update:

```bash
npx skills add google/skills --skill google-cloud-waf-sustainability
```

```bash
npx skills update
```

- When prompted, specify the AI agents for which to install the skill and the installation scope (project or global). If `npx` is not available, install Node.js, which includes `npm` and `npx`.

### Core principles

The recommendations in the sustainability pillar are mapped to these core principles:

- Use regions that consume low-carbon energy
- Optimize AI and ML workloads for energy efficiency
- Optimize resource usage for sustainability
- Develop energy-efficient software
- Optimize data and storage for sustainability
- Continuously measure and improve sustainability
- Promote a culture of sustainability
- Align sustainability practices with industry guidelines

## Notes

- Source inconsistency: the source says cloud data centers "are built for high power usage effectiveness (PUE)". The Google data center efficiency page (https://www.google.com/about/datacenters/efficiency/, retrieved 2026-11-30) states that "A PUE closer to 1.0 means nearly all the energy is used for computing." A lower PUE is more efficient, so read the source as "a low PUE" (Google reports a 2025 fleet-wide average of 1.09).
- Google also publishes these guidelines as Agent Skills (`google-cloud-waf-*`), installed with the command above; this page is this repository's own distillation of the same official page.
- The environmental report named by the source: https://sustainability.google/google-2026-environmental-report/ ; shared responsibility page: https://docs.cloud.google.com/architecture/framework/security/shared-responsibility-shared-fate ; TELUS collaboration: https://cloud.google.com/blog/topics/sustainability/google-cloud-and-telus-collaborate-for-sustainability
- Source: https://docs.cloud.google.com/architecture/framework/sustainability (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [low-carbon-regions.md](./low-carbon-regions.md)
- [ai-ml-energy-efficiency.md](./ai-ml-energy-efficiency.md)
- [optimize-resource-usage.md](./optimize-resource-usage.md)
- [energy-efficient-software.md](./energy-efficient-software.md)
- [optimize-storage.md](./optimize-storage.md)
- [continuously-measure-improve.md](./continuously-measure-improve.md)
- [culture.md](./culture.md)
- [industry-guidelines.md](./industry-guidelines.md)
