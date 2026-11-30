---
source: https://docs.cloud.google.com/architecture/framework/sustainability/culture
---

# Promote a culture of sustainability

This principle in the sustainability pillar provides recommendations to build a culture where teams across the organization are aware of and proficient in sustainability practices.

## Signature / Usage

### Principle overview

- Applying sustainability practices needs a cultural shift driven by education and accountability, not only tools and techniques.
- *Awareness of sustainability*: the contextual knowledge that every architectural and operational decision has tangible effects; the cloud is driven by physical resources that consume energy and produce carbon emissions.
- *Proficiency in sustainability practices*: knowledge to interpret carbon emissions data, experience implementing cloud sustainability governance, and technical skills to refactor code for energy efficiency.
- To align sustainability practices with organizational goals, teams need to understand how energy usage by cloud infrastructure and software contributes to the organization's carbon footprint.
- Well-planned training helps all stakeholders (developers, architects, finance professionals, operations engineers) understand the sustainability context of daily work, moving from passive compliance to active optimization. Sustainability becomes a core non-functional requirement (NFR) like security, cost, performance, and reliability.

### Provide business context and alignment with organizational goals

Sustainability isn't just a technical exercise; it requires a cultural shift that aligns individual actions with the environmental mission of the organization. When teams understand the *why* behind sustainability initiatives, they are more likely to adopt them as core principles rather than as optional tasks.

- **Connect to the big picture**: help teams see how individual choices (selecting a low-carbon region, optimizing a data pipeline) contribute to overall sustainability commitments; communicate effects on the local community and industry; turn abstract carbon metrics into tangible indicators of progress toward corporate social responsibility (CSR) goals. The source's example message credits migrating a data analytics engine to the us-central1 Low CO2 region and upgrading clusters to C4A Axion-based instances with a 75% reduction in carbon intensity, equal to a reduction of 12 metric tons of CO2 equivalent that quarter, included in the Q4 board newsletter.
- **Communicate financial and sustainability goals**: widely share goals and progress to the extent feasible (transparency is critical for aligning practices with goals); highlight sustainability progress in the annual financial statements, so technical teams view their work as a vital part of the organization's public-facing commitments and financial health.
- **Embrace a shared fate mindset**: Google is responsible for sustainability *of* the cloud (infrastructure and data center efficiency); the customer is responsible for sustainability of resources and workloads *in* the cloud; framing this as a partnership of shared fate reinforces that the organization and Google work together to achieve optimal environmental outcomes.

### Provide role-based sustainability training

Tailor training to job roles so sustainability is a practical skill (see the table below).

### Advocate for sustainability and recognize success

To sustain long-term progress, move beyond internal technical fixes and begin influencing partners and the industry.

- **Empower managers to advocate**: give managers the data and permissions to prioritize environmental impact like speed-to-market and cost, so they see sustainability as a quality and efficiency standard and advocate for provider features such as more granular carbon data and newer, greener processors in specific regions.
- **Align with industry standards and frameworks**: align internal practices with recognized global and regional standards to keep efforts credible and measurable.

### Incentivize sustainability efforts

Teams must realize the value of prioritizing sustainability for it to become an enduring part of the engineering culture. Transition from high-level goals to specific, measurable KPIs that reward improvement and efficiency.

- **Define carbon KPIs and NFRs**: treat sustainability as a core technical requirement; carbon KPIs make the impact visible and actionable. Examples of carbon KPIs are grams of CO2 equivalent per million requests or carbon-intensity per AI training run. Integrate sustainability into NFRs for every new project: the system must also stay within a defined carbon emissions budget, just as it must meet a latency or availability target.
- **Measure return on effort**: help teams tell high-impact, low-effort wins (such as shifting a batch job to a different region) from complex code refactoring with minimal gains; when a team picks a more efficient processor family, it must know how much carbon emission was avoided relative to the migration effort.
- **Recognize and celebrate carbon reduction**: sustainability impact is often hidden in the background of infrastructure; to build momentum, make successes visible to the entire organization, for example by using annotations in monitoring dashboards to mark when a team deployed a sustainability optimization, so teams can point to data in the dashboard and claim recognition for their successes.

## Options / Props

| Role | Training focus |
|---|---|
| Data scientists and ML engineers | **Carbon-intensity of compute** : Demonstrate the differences between running AI training jobs on legacy systems versus purpose-built AI accelerators. Highlight how a model with fewer parameters can produce the required accuracy with significantly lower energy consumption. |
| Developers | **Code efficiency and resource consumption**: Illustrate how high-latency code or inefficient loops translate directly to extended CPU runtime and increased energy consumption. Emphasize the importance of lightweight containers and the need to optimize application performance to reduce the environmental footprint of software. |
| Architects | **Sustainable by design** : Focus on region selection and workload placement. Show how choosing a Low CO~2~ region with a high percentage of renewable energy (like `northamerica-northeast1`) fundamentally changes the carbon profile of your entire application stack before you write a single line of code. |
| Platform engineers and operations engineers | **Maximizing utilization**: Emphasize the environmental cost of idle resources and over-provisioning. Present scenarios for automated scaling and right-sizing to ensure that cloud resources are used efficiently. Explain how to create and track sustainability-related metrics like utilization and how to translate metrics like compute time into equivalent metrics of carbon emissions. |
| FinOps | **Unit economics of carbon**: Focus on the relationship between financial spend and environmental impact. Demonstrate how GreenOps practices let an organization track carbon per transaction, which helps to make sustainability a key performance indicator (KPI) that's as critical as conventional KPIs like cost and utilization. |
| Product managers | **Sustainability as a feature**: Demonstrate how to integrate carbon-reduction goals into product roadmaps. Show how simplified user journeys can help to reduce the energy consumption by both cloud resources and end-user devices. |
| Business leaders | **Strategic alignment and reporting**: Focus on how cloud sustainability affects environmental, social, and governance (ESG) scores and public reputation. Illustrate how sustainability choices help to reduce regulatory risk and fulfill commitments to the community and industry. |

## Notes

- Source: https://docs.cloud.google.com/architecture/framework/sustainability/culture (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [sustainability.md](./sustainability.md)
- [continuously-measure-improve.md](./continuously-measure-improve.md)
- [industry-guidelines.md](./industry-guidelines.md)
