---
source: https://docs.cloud.google.com/architecture/framework/sustainability/continuously-measure-improve
---

# Continuously measure and improve sustainability

This principle in the sustainability pillar provides recommendations to measure and continuously improve the sustainability of workloads in Google Cloud. Every resource created in the cloud has an associated carbon footprint, so carbon data must be part of the operational feedback loop. The recommendations provide a framework for using Carbon Footprint to quantify carbon emissions, identify carbon hotspots, implement targeted workload optimizations, and verify the outcomes, aligning cost optimization goals with verifiable carbon reduction targets.

## Signature / Usage

### Carbon Footprint reporting methodology

The recommendations are structured as phases of maturity for implementing sustainable-by-design cloud operations. Verifiable metrics let you translate sustainability goals to actions.

- The report is "transparent, auditable, and globally-aligned" and adheres to international standards, primarily the Greenhouse Gas (GHG) Protocol.
- It uses location-based accounting (based on the local grid's emissions factor) and market-based accounting (considers Google's purchases of carbon-free energy (CFE)). The dual approach shows both the physical-grid impact and the carbon benefit of workloads.
- Methodology details (data sources, Scope-3 inclusions, customer allocation model) are in the Carbon Footprint reporting methodology page.

### Phase 1: Establish a baseline

Set up the necessary tools and ensure that data is accessible and correctly integrated.

1. **Grant permissions**: give teams like FinOps, SecOps, and platform engineering access to the Carbon Footprint dashboard in the Google Cloud console by granting the Carbon Footprint Viewer role (`roles/billing.carbonViewer`) in IAM for the appropriate billing account.
2. **Automate data export**: before exporting, ensure the resource hierarchy (folders and projects) and resource annotations (tags and labels) accurately reflect the business units; Carbon Footprint data is aggregated at the project level, so a well-defined hierarchy is essential for attributing emissions. Configure automated export of Carbon Footprint data to BigQuery for deep analysis, correlation with cost and usage data, and custom reports.
3. **Define carbon-related KPIs**: connect emissions to business value. Example: carbon intensity as kilograms of CO2 equivalent per customer, transaction, or revenue unit.

### Phase 2: Identify carbon hotspots

Identify the areas that have the largest environmental impact by analyzing the granular data in the Carbon Footprint report.

- **Prioritize by scope**: analyze the dashboard by project, region, and service to find the largest gross emitters.
- **Use dual-accounting**: consider both location-based emissions (impact of the local grid) and market-based emissions (benefit of Google's CFE investments).
- **Correlate with cost**: join carbon data in BigQuery with billing data. Cost can only be an initial indicator: in high-cost regions with high CFE scores, workloads might have high cost but low market-based emissions. Always validate optimization assumptions against real location-based and market-based metrics.
- **Annotate data to measure return on effort (ROE)**: annotate carbon data in BigQuery with events like right-sizing a resource or decommissioning a large service, to attribute reductions in carbon emission and cost to specific initiatives.

### Phase 3: Implement targeted optimization

This is the execution phase for implementing sustainable-by-design cloud operations: optimize specific resources identified as significant drivers of cost and carbon emissions.

- **Decommission unattended projects**: as part of ITSM workflows, regularly check the unattended project recommender integrated with Carbon Footprint data; automate review and eventual removal of unused projects through tracked engineering tickets, to achieve immediate, verified reductions in carbon emissions and cost.
- **Right-size resources**: match provisioned capacity to utilization using Active Assist right-sizing recommenders such as machine type recommendations for Compute Engine VMs; for compute-intensive tasks and AI workloads use the most efficient machine types and AI models.
- **Adopt carbon-aware scheduling**: for batch workloads that aren't time-critical, integrate regional CFE data into scheduling logic; where feasible limit creation of new resources to low-carbon regions with the resource locations constraint in Organization Policy Service.
- **Reduce data sprawl**: implement data governance policies so infrequently accessed data moves to a cold storage class (Nearline, Coldline, or Archive) or is permanently deleted, which helps to reduce the energy cost of storage resources.
- **Refine application code**: fix code-level inefficiencies that cause excessive resource usage or unnecessary computation.

### Phase 4: Institutionalize your sustainability practices and reporting

Embed carbon measurement into the governance framework so the organization has the capabilities and controls necessary for continuous sustainability improvements and verifiable reporting.

- **Implement GreenOps governance**: establish a formal GreenOps function or working group to integrate Carbon Footprint data with Cloud Billing data; integrate monthly BigQuery carbon exports into existing FinOps dashboards such as Looker. Presenting carbon and cost data in a single interface helps ensure sustainability is part of the standard operational review cycle. This function must define accountability for carbon reduction targets across projects, align cost optimization with sustainability goals, and implement reporting to track carbon efficiency against spending.
- **Use Carbon Footprint data for reporting and compliance**: use the verified, auditable data in BigQuery to create formal environmental, social, and governance (ESG) disclosures, to meet stakeholder demands for transparency and help ensure compliance with mandatory and voluntary regulations.
- **Invest in training and awareness**: mandatory sustainability training for relevant technical and non-technical teams, including how to access and interpret Carbon Footprint data and apply optimization recommendations in their daily workflows and design choices (see Provide role-based sustainability training in the culture page).
- **Define carbon requirements**: incorporate carbon emission metrics as non-functional requirements (NFR) in acceptance criteria for new deployments, so architects and developers prioritize low-carbon design options from the start of the application development lifecycle.
- **Automate GreenOps**: automate implementation of Active Assist recommendations with scripts, templates, and infrastructure-as-code (IaC) pipelines, so teams apply recommendations consistently and rapidly across the organization.

## Options / Props

| Phase | Focus |
|-------|-------|
| Phase 1: Establish a baseline | Permissions, automated BigQuery export, carbon KPIs |
| Phase 2: Identify hotspots | Scope prioritization, dual-accounting, cost correlation, ROE annotations |
| Phase 3: Implement targeted optimization | Decommission, right-size, carbon-aware scheduling, data sprawl, code |
| Phase 4: Institutionalize | GreenOps, ESG reporting, training, carbon NFRs, automation |

## Notes

- Links named by the source: Carbon Footprint https://cloud.google.com/carbon-footprint ; IAM roles https://docs.cloud.google.com/carbon-footprint/docs/iam#standard-roles ; export https://docs.cloud.google.com/carbon-footprint/docs/export ; methodology https://docs.cloud.google.com/carbon-footprint/docs/methodology ; unattended project recommender https://docs.cloud.google.com/recommender/docs/unattended-project-recommender ; machine type recommendations https://docs.cloud.google.com/compute/docs/instances/apply-machine-type-recommendations-for-instances ; Region Picker https://cloud.withgoogle.com/region-picker/
- Resource hierarchy and IAM setup belong to `gcp-foundation`; BigQuery export and analysis to `gcp-bigquery`.
- Source: https://docs.cloud.google.com/architecture/framework/sustainability/continuously-measure-improve (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [sustainability.md](./sustainability.md)
- [culture.md](./culture.md)
- [industry-guidelines.md](./industry-guidelines.md)
- [low-carbon-regions.md](./low-carbon-regions.md)
