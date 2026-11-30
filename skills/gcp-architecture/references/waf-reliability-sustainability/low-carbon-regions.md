---
source: https://docs.cloud.google.com/architecture/framework/sustainability/low-carbon-regions
---

# Use regions that consume low-carbon energy

This principle in the sustainability pillar provides recommendations to help you select low-carbon regions for your workloads in Google Cloud.

## Signature / Usage

### Principle overview

The choice of Google Cloud region affects the carbon footprint of a workload. The region-selection strategy must include:

- **Data-driven selection**: prioritize regions using the Low CO2 indicator and the carbon-free energy (CFE) metric.
- **Policy-based governance**: restrict resource creation to environmentally optimal locations with the resource locations constraint in Organization Policy Service.
- **Operational flexibility**: use techniques like time-shifting and carbon-aware scheduling to run batch workloads during hours when the carbon intensity of the electrical grid is lowest.

Other factors to consider alongside electricity:

- **Data residency and sovereignty**: the location where you need to store data is a foundational factor in choosing a region and affects compliance with local data residency requirements.
- **Latency for end users**: geographical distance between end users and the regions where applications are deployed affects user experience and performance.
- **Cost**: pricing for Google Cloud resources can differ across regions.

Tools: Google Cloud Region Picker (select regions by carbon footprint, cost, and latency requirements) and Cloud Location Finder (find cloud locations in Google Cloud and other providers by proximity, CFE usage, and other parameters).

### Understand the carbon intensity of cloud regions

- Data centers in a region use energy from the electrical grid where the region is located. Google measures a region's carbon impact with the CFE metric, calculated every hour. CFE is "the percentage of carbon-free energy out of the total energy that's consumed during an hour".
- The CFE metric depends on two factors: the type of power-generation plants supplying the grid during a given period, and Google-attributed clean energy supplied to the grid during that time.
- Aggregated average hourly CFE% per region is published in "Carbon-free energy for Google Cloud regions"; the data is also available in machine-readable form from the `GoogleCloudPlatform/region-carbon-info` GitHub repository and a BigQuery public dataset.

### Incorporate CFE in your location-selection strategy

- Select the cleanest region for applications. For a long-running application, run it in the region with the highest CFE%. For batch workloads there is greater flexibility because you can predict when the workload must run.
- Select low-carbon regions: certain Google Cloud website pages and location selectors in the Google Cloud console show the Low CO2 indicator for regions with the lowest carbon impact.
- Restrict resource creation to specific low-carbon regions with the resource locations Organization Policy constraint. For example, to allow resources only in US-based low-carbon regions, create a constraint that specifies the `in:us-low-carbon-locations` value group.
- Also consider best practices for region selection: data residency requirements, latency to end users, redundancy of the application, availability of services, and pricing.

### Use time-of-day scheduling

- Carbon intensity of a grid can vary significantly through the day, depending on the energy-source mix. Schedule flexible or non-urgent workloads to run when the grid has a higher proportion of CFE.
- Many grids have higher CFE percentages during off-peak hours or when renewable sources like solar and wind supply more power. Scheduling compute-intensive tasks such as model training and large-scale batch inference during higher-CFE hours can "significantly reduce the associated carbon emissions without affecting performance or cost". This approach is *time-shifting*.

## Options / Props

| Element | Mechanism named in the source |
|---------|-------------------------------|
| Data-driven selection | Low CO2 indicator; CFE metric |
| Policy-based governance | Organization Policy `resource locations` constraint (for example `in:us-low-carbon-locations`) |
| Operational flexibility | Time-shifting; carbon-aware scheduling of batch workloads |

## Notes

- Organization policy setup belongs to `gcp-foundation`.
- Links named by the source: Carbon-free energy for Google Cloud regions https://cloud.google.com/sustainability/region-carbon ; Region Picker https://cloud.withgoogle.com/region-picker/ ; Cloud Location Finder https://docs.cloud.google.com/location-finder/docs/overview ; resource locations constraint https://docs.cloud.google.com/organization-policy/restrict-locations ; region selection best practices https://docs.cloud.google.com/solutions/best-practices-compute-engine-region-selection ; data residency https://docs.cloud.google.com/assured-workloads/docs/data-residency ; region-carbon-info https://github.com/GoogleCloudPlatform/region-carbon-info
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/sustainability/low-carbon-regions (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [sustainability.md](./sustainability.md)
- [ai-ml-energy-efficiency.md](./ai-ml-energy-efficiency.md)
- [continuously-measure-improve.md](./continuously-measure-improve.md)
