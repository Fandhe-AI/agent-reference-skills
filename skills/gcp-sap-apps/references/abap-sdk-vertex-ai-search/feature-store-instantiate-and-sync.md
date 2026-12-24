---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/use-feature-store
---

# Feature Store: instantiate and sync an online store (Agent Platform SDK for ABAP)

The Agent Platform SDK for ABAP (on-premises or any cloud edition v1.15; SAP BTP edition v1.1) uses Agent Platform Feature Store, a managed, cloud-native service for ML feature data kept in a BigQuery table or view for online serving. This page covers the prerequisites, the class `/GOOG/CL_FEATURE_STORE`, and syncing the feature views of an online store with the BigQuery data source. Serving features and nearest-neighbor search are on the next page.

Typical Feature Store workflow in the source: prepare your SAP data source in BigQuery, register data sources by creating feature groups and features, set up online store and feature view resources, then serve the latest feature values or run a similarity search.

## Signature / Usage

### Instantiate the ABAP class for Feature Store

```abap
DATA(lo_client) = NEW /goog/cl_feature_store(
                          iv_key_name         = 'CLIENT_KEY'
                          iv_location         = 'LOCATION_ID'
                          iv_feature_store_id = 'FEATURE_ONLINE_STORE_NAME' ).
```

### Connection setup for syncing (regional endpoint)

Feature Store is accessed through a regional endpoint, for example `us-east1-aiplatform.googleapis.com` for a Feature Store in `us-east1`.

- On-premises or any cloud edition: create an RFC destination (transaction `SM59`, **Connection Type** `G - HTTP connection to external server`, **Target Host** the regional endpoint, **Service No.** `443`, **SSL Certificate** `DFAULT SSL Client (Standard)` on the **Logon & Security** tab), then add a service mapping entry in `/GOOG/SDK_IMG` (or `SPRO` > **SAP Reference IMG**) under **ABAP SDK for Google Cloud > Basic Settings > Configure Service Mapping** with the service name `aiplatform:v1` (see Options / Props).
- SAP BTP edition: create a communication system (**Host name** the regional endpoint, **Port** `443`, outbound user authentication method **None**), a communication arrangement for the scenario **Authentication using Workload Identity Federation** (`/GOOG/COM_SDK_SRV`), and a client key in the **Google SDK: Main Configuration** app (authentication type **W (Workload Identity Federation)**) whose communication map has the default `authentication` entry plus an `aiplatform:v1` entry. **Check connection** validates the configuration.

The Console / SAP GUI / Fiori click-paths are summarized, not reproduced.

### Sync Feature Store

`SYNC_FEATURE_DATA_TO_FS` starts a data sync in a feature view and returns a feature view sync ID.

```abap
DATA(lv_feature_view_sync_id) = lo_client->sync_feature_data_to_fs(
                                             iv_feature_view_id = 'FEATURE_VIEW_NAME'
                                        )->get_feature_sync_id( ).
```

### Get the status of Feature Store sync

`GET_FEATURE_SYNC_STATUS` returns one of the statuses `C: Complete`, `R: Running`, or `F: Failed`, along with the error message, if any.

```abap
DATA(ls_status) = lo_client->get_feature_sync_status(
                               iv_feature_view_id     = 'FEATURE_VIEW_NAME'
                               iv_feature_sync_id     = 'FEATURE_VIEW_SYNC_ID'
              )->get_feature_sync_status( ).
```

### Sync Feature Store by using an SAP background job (on-premises or any cloud edition only)

`SYNC_FEATURE_DATA_TO_FS_BGJOB` creates a background job in your SAP system that starts the sync and checks its status every 30 seconds. If the sync is completed or failed, the job completes with a message accordingly. If the sync is running, the job runs until the specified `TIMEOUT`; after the timeout the job completes but the sync continues to run. The method returns a background job name and the corresponding ID, which you can monitor from within SAP.

```abap
DATA(ls_bgjob_details) = lo_client->sync_feature_data_to_fs_bgjob(
                                       iv_feature_view_id = 'FEATURE_VIEW_NAME'
                                       iv_timeout         = TIMEOUT
                                 )->get_background_job_details( ).
```

## Options / Props

### Prerequisites

| Item | Requirement |
| --- | --- |
| Agent Platform API | Enabled in the Google Cloud project |
| SDK | Agent Platform SDK for ABAP installed in the SAP environment |
| Authentication | Set up to access the Agent Platform API |
| Online feature serving | Set up. The source points to the Jupyter Notebook tutorials for Feature Store (https://docs.cloud.google.com/vertex-ai/docs/tutorials/jupyter-notebooks) |

### Service mapping entry (on-premises or any cloud edition)

| Name | Service Name | RFC Destination |
| --- | --- | --- |
| Client key for authentication. | `aiplatform:v1` | Name of the RFC destination. |

### Placeholders

| Placeholder | Description |
| --- | --- |
| `CLIENT_KEY` | The client key configured for authentication |
| `LOCATION_ID` | Region where the online store is located, such as `us-central1` |
| `FEATURE_ONLINE_STORE_NAME` | The name of the online store containing the feature view |
| `FEATURE_VIEW_NAME` | The name of the feature view for which to start or check the data sync |
| `FEATURE_VIEW_SYNC_ID` | The feature view sync ID received from the sync call |
| `TIMEOUT` | Time in seconds after which the background job times out. This timeout doesn't impact the Feature Store sync |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/use-feature-store (on-premises or any cloud edition v1.15) and https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/vertex-ai-sdk/use-feature-store (SAP BTP edition v1.1); retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0.
- Edition differences: the SAP BTP twin has no `SYNC_FEATURE_DATA_TO_FS_BGJOB` section; on-premises uses RFC destinations and the service mapping table, SAP BTP uses communication systems, arrangements and the client key's communication map.
- The source writes the SSL Certificate option as `DFAULT SSL Client (Standard)`; kept verbatim.
- Regional endpoints: https://docs.cloud.google.com/vertex-ai/docs/reference/rest#service-endpoint. For SAP BTP errors the source points to https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/troubleshooting.
- Feature Store itself (feature groups, online stores, feature views) is covered by the gcp-agent-platform-ml skill; Agent Platform by gcp-agent-platform; BigQuery by gcp-bigquery. Authentication methods and client keys are in the category abap-sdk-authentication.
- Install, authentication and parameter setup are in the category abap-sdk-vertex-ai-setup (https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/vertex-ai-sdk/install-configure-vertex-ai-sdk-abap).
- These steps change SAP configuration and start syncs against a production Feature Store; try them in a non-production system and project first.
- Class reference not collected: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/reference/overview (BTP: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/reference/overview).
- On-premises or any cloud edition 1.16 and later: dialog and background users who call Google Cloud APIs need authorization object `S_RFC_ADM` with `ACTVT = 03` (display) on each configured RFC destination. Only this point was added from the newer source; the rest of the page is as of its own retrieval date.
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config (RFC destination authorization, v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).

## Related

- [feature-store-serve-and-search.md](./feature-store-serve-and-search.md)
- [generate-embeddings.md](./generate-embeddings.md)
- [vector-search-index-create-and-deploy.md](./vector-search-index-create-and-deploy.md)
