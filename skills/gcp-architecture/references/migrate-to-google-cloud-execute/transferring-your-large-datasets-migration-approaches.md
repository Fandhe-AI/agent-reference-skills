---
source: https://docs.cloud.google.com/architecture/migration-to-google-cloud-transferring-your-large-datasets
---

# Migrate to Google Cloud: Transfer your large datasets (data migration approaches, preparation, integrity)

Steps 4 to 6 of the large dataset transfer guide: four data migration approaches (scheduled maintenance, continuous replication, Y (writing and reading), data-access microservice), preparing for the transfer (pricing, functional and performance testing), and ensuring transfer integrity.

## Signature / Usage

### Step 4: Evaluating data migration approaches

General steps:

1. Transfer data from the legacy site to the new site.
2. Resolve any data integration issues that arise, for example synchronizing the same data from multiple sources.
3. Validate the data migration.
4. Promote the new site to be the primary copy.
5. When you no longer need the legacy site as a fallback option, retire it.

Base the approach on: how much data to migrate; how often it changes; whether you can afford the downtime of a cut-over window; your current data consistency model. "There is no best approach; choosing one depends on the environment and on your requirements."

The data-access microservice approach is the preferred option in a microservices architecture. The other approaches are useful for data migration and for the transition period needed to modernize infrastructure toward the data-access microservice approach. Before following any approach, set up the required infrastructure in the new environment.

#### Scheduled maintenance (one-time migration, "big bang migration")

Ideal if workloads can afford a cut-over window that you can plan.

1. Copy data from the legacy site to the new site (minimizes the cut-over window; afterwards only data changed during the window must be copied).
2. Perform data validation and consistency checks comparing legacy and new data.
3. Stop the workloads and services that have write access to the copied data.
4. Synchronize changes that occurred after the initial copy.
5. Refactor workloads and services to use the new site.
6. Start your workloads and services.
7. When you no longer need the legacy site as a fallback, retire it.

Places most of the burden on the operations side, because minimal refactoring is needed.

#### Continuous replication (online migration, "trickle migration")

Builds on scheduled maintenance by adding a continuous replication mechanism after the initial copy and validation. Consider the rate at which changes are applied; keeping two systems synchronized can be challenging. It is more complex than scheduled maintenance but minimizes the cut-over window because less data must be synchronized.

1. Copy data from the legacy site to the new site.
2. Perform data validation and consistency checks.
3. Set up a continuous replication mechanism from the legacy site to the new site.
4. Stop the workloads and services that have access to the data to migrate.
5. Refactor workloads and services to use the new site.
6. Wait for the replication to fully synchronize the new site with the legacy site.
7. Start your workloads and services.
8. When you no longer need the legacy site as a fallback, retire it.

Also places most of the burden on the operations side.

#### Y (writing and reading)

For hard high-availability requirements where a cut-over window is unaffordable. A form of parallel migration: the workload writes and reads data in both the legacy site and the new site during the migration (the letter Y represents the data flow).

1. Refactor workloads and services to write data both to the legacy site and the new site, and to read from the legacy site.
2. Identify data written before writes were enabled in the new site and copy it from the legacy site to the new site; together with the refactoring this aligns the data stores.
3. Perform data validation and consistency checks comparing legacy and new data.
4. Switch read operations from the legacy site to the new site.
5. Perform another round of validation and consistency checks.
6. Disable writing in the legacy site.
7. When you no longer need the legacy site as a fallback, retire it.

Shifts most of the effort from operations to development because of multiple refactorings.

#### Data-access microservice

Reduces the Y approach's refactoring effort by centralizing data reads and writes in a scalable microservice that is the only entry point to the data storage layer and acts as a proxy. Maximum flexibility: it can be refactored without impacting other components and without a cut-over window. Refactoring focuses on this service alone.

1. Refactor the data-access microservice to write data both in the legacy site and the new site; reads go against the legacy site.
2. Identify data written before writes were enabled in the new site and copy it from the legacy site to the new site.
3. Perform data validation and consistency checks.
4. Refactor the microservice to read from the new site.
5. Perform another round of validation and consistency checks.
6. Refactor the microservice to write only in the new site.
7. When you no longer need the legacy site as a fallback, retire it.

Places most of the burden on the development side, but significantly lighter than Y (writing and reading).

### Step 5: Preparing for your transfer

For a large transfer, or one with significant dependencies, customers typically go through:

1. Pricing and ROI estimation.
2. Functional testing: confirm the product can be set up, network connectivity (where applicable) works, and a representative sample of data (including accompanying non-transfer steps such as moving a VM instance) can be moved to the destination. Usually possible before allocating all resources such as transfer machines or bandwidth. Goals: confirm you can install and operate the transfer; surface project-stopping issues that block data movement (for example, network routes) or operations (for example, training needed on a non-transfer step).
3. Performance testing: after production resources are allocated, run a transfer on a large sample of data (typically 3--5%) to confirm you can consume all allocated resources and achieve expected speeds, and to surface and fix bottlenecks (for example, a slow source storage system).

### Step 6: Ensuring the integrity of your transfer

- Enable versioning and backup on your destination to limit the damage of accidental deletes.
- Validate your data before removing the source data.
- For large-scale transfers (petabytes, billions of files), a baseline latent error rate of the source storage system as low as 0.0001% still results in a loss of thousands of files and gigabytes. Typically source applications already tolerate these errors, so extra validation isn't necessary; in exceptional scenarios (for example, long-term archive) more validation is necessary before it's considered safe to delete data from the source.
- Depending on application requirements, run data integrity tests after the transfer. Many transfer products have built-in integrity checks, but depending on your risk profile you might do extra checks before deleting source data, for example confirm that an independently recorded and computed checksum matches the data written at the destination, or confirm that a dataset used by the application transferred successfully.

## Options / Props

| Approach | Cut-over window | Burden | When to use |
|---|---|---|---|
| Scheduled maintenance | Required; planned | Operations; minimal refactoring | Workloads can afford a cut-over window |
| Continuous replication | Smaller, because less data must be synchronized | Operations; more complex than scheduled maintenance | Workloads cannot afford a long cut-over window |
| Y (writing and reading) | For workloads that cannot afford the downtime of a cut-over window | Development; multiple refactorings | Hard high-availability requirements |
| Data-access microservice | Not required | Development; lighter than Y | Preferred in a microservices architecture; maximum flexibility |

## Notes

- Source: https://docs.cloud.google.com/architecture/migration-to-google-cloud-transferring-your-large-datasets (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The table in Options / Props summarizes the source's prose; the source has no such table.

## Related

- [transferring-your-large-datasets.md](./transferring-your-large-datasets.md)
- [deploying-your-workloads.md](./deploying-your-workloads.md)
