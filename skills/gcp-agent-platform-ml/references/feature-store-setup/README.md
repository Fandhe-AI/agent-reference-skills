# feature-store-setup

| Name | Description | Path |
| --- | --- | --- |
| Feature Store Overview | BigQuery-based Feature Store, data model, resources, online serving, constraints | [overview.md](./overview.md) |
| Online Serving Types | Bigtable vs Optimized (Deprecated) online serving, null-value setup | [online-serving-types.md](./online-serving-types.md) |
| Prepare a BigQuery Data Source | Entity ID, timestamp, embedding columns, data types, location | [prepare-data-source.md](./prepare-data-source.md) |
| Create a Feature Group | Register a BigQuery table or view (Python, REST) | [create-featuregroup.md](./create-featuregroup.md) |
| Create a Feature | Map a BigQuery column to a feature (Python, REST) | [create-feature.md](./create-feature.md) |
| Create an Online Store Instance | Bigtable / Optimized online stores, CMEK, Private Service Connect | [create-onlinestore.md](./create-onlinestore.md) |
| Manually Start a Data Sync | `featureViews.sync` for scheduled sync | [sync-data.md](./sync-data.md) |
| List Data Syncs in a Feature View | `featureViewSyncs.list` | [list-data-syncs.md](./list-data-syncs.md) |
| Serve Historical Features | Offline serving of historical values from BigQuery (Preview) | [serve-historical-features.md](./serve-historical-features.md) |
