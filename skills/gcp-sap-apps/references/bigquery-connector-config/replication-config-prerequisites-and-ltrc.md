---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-storage-write-api
---

# Replication configuration: prerequisites, SAP roles and LTRC configuration

First part of configuring the BigQuery Connector for SAP for any of the three replication paths: CDC replication through Pub/Sub, streaming data replication to BigQuery, and file-based replication to Cloud Storage. It covers the prerequisites per path, SAP roles and authorizations, and the SAP LT Replication Server replication configuration in `LTRC`. Continue with [replication-config-mass-transfer.md](./replication-config-mass-transfer.md).

## Signature / Usage

### Create a dead-letter topic (CDC replication through Pub/Sub)

When a BigQuery subscription fails to write messages to the target BigQuery table, Pub/Sub publishes the undeliverable messages to a dead-letter topic after all retries. You must create it manually as a standard Pub/Sub topic (https://docs.cloud.google.com/pubsub/docs/create-topic). One dead-letter topic can serve several replication loads, or you can create one per load. You name it in the **Dead Letter Queue** field of the table attributes. To analyze or reprocess failed messages, create another BigQuery subscription on the dead-letter topic (see "Monitor dead-letter topic for failed messages" in https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#monitor-dead-letter-topic).

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/topics/create (gcloud 593.0.0 help):

```bash
gcloud pubsub topics create mytopic
```

### Create SAP roles and authorizations

1. With transaction `PFCG`, define a role for the BigQuery Connector for SAP.
2. Grant the role access to the custom transactions (table below).
3. To limit the role to specific configurations, specify the authorization group of each configuration with the `ZGOOG_MTID` authorization object, for example `Activity 01` and `Authorization Group AUTH_GROUP_1,AUTH_GROUP_N`. `AUTH_GROUP_01` and `AUTH_GROUP_N` are values defined in the SAP LT Replication Server configuration. The authorization groups specified for `ZGOOG_MTID` must match the groups specified for the role in the SAP `S_DMIS_SLT` authorization object.

Read-only role for viewing settings: `PFCG`, define a role, grant access to `/GOOG/SLT_SETT_DISP`, add `ZGOOG_MTID` with `Activity 03` and `Authorization Group = *`, generate the role profile and assign users.

Access to the configuration tables `/GOOG/CLIENT_KEY` and `/GOOG/SERVIC_MAP` (custom authorization group `ZSGC`): identify the users and roles, open the role in `PFCG`, **Authorizations** tab, **Change Authorization Data**, add `S_TABU_DIS` with **Activity** `02` (Change) or `03` (Display) and **Authorization Group** `ZSGC`, **Save**, then click the **Generate** icon to update the role profile.

### Create an SAP LT Replication Server replication configuration

Use transaction `LTRC`. If SAP LT Replication Server runs on a different server than the source SAP system, confirm an RFC connection exists between them first. Some settings affect performance; see the *Performance Optimization Guide* for your SAP LT Replication Server version in the SAP Help Portal (https://help.sap.com/viewer/product/SAP_LANDSCAPE_TRANSFORMATION_REPLICATION_SERVER/LATEST/en-US).

DMIS 2011 SP17, DMIS 2018 SP02, or later:

1. `LTRC`, click the **Create configuration** icon; the wizard opens.
2. **Specify General Data**: enter **Configuration Name** and **Description**; optionally an **Authorization Group**; if the **Application** field appears (such as in SAP S/4HANA systems) enter `/GOOG/SLT_BQ` or `ZGOOG_SLT_BQ` (in SAP ECC systems you specify it later in **Specify Transfer Settings**); **Next**.
3. **Source System Connection Details**: select **RFC Connection**, enter the **RFC Destination** to the source system, select **Allow Multiple Usage** and **Read from Single Client** as appropriate; **Next**. For a database source you can select **DB Connection** if already defined with transaction `DBACOCKPIT`.
4. **Target System Connection Details**: select **Other**; in **Scenario** select **SLT SDK**; **Next**.
5. **Specify Transfer Settings**: enter the **Application** (`/GOOG/SLT_BQ` or `ZGOOG_SLT_BQ`) if the field appears here (SAP ECC); enter starting values for **Number of Data Transfer Jobs**, **Number of Initial Load Jobs** and **Number of Calculation Jobs**; in **Replication Options** select **Real Time**; **Next**.
6. Review, **Save**, and note the three-digit ID in the **Mass Transfer** column for later.

DMIS 2011 SP16, DMIS 2018 SP01, or earlier:

1. `LTRC`, click **New**.
2. **Specify Source System**: connection type **RFC Connection**, enter the RFC connection name, ensure **Allow Multiple Usage** is selected.
3. **Specify Target System**: enter the connection data to the target system, connection type **RFC Connection**, **Scenario for RFC Communication** **Write Data to Target Using BAdI** (the RFC connection is set to **NONE** automatically).
4. **Specify Transfer Settings**: press **F4 Help**; the application defined previously appears in **Application**. The source defines no application in this procedure; the applications that exist after installing the connector transport are `/GOOG/SLT_BQ` and `ZGOOG_SLT_BQ` (the latter when the `/GOOG/` namespace is not registered; see the installation verification in overview-and-installation of the planning category), so select one of them.
5. Note the three-digit ID in the **Mass Transfer** column.

## Options / Props

### Prerequisites by replication path

| Replication path | Prerequisites |
|---|---|
| CDC replication through Pub/Sub | BigQuery Connector for SAP version 2.9 or later installed; authentication set up for the Pub/Sub API; dead-letter topic created. With streaming data replication on version 2.8 or earlier, update the connector to the latest version and follow the migration steps (https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations#bqc4sap-operations-bqc-update, https://docs.cloud.google.com/sap/docs/bq-connector/latest/migration) |
| Streaming data replication | Connector installed; authentication set up to access the BigQuery API |
| File-based replication to Cloud Storage | Connector installed; authentication set up to access the Cloud Storage JSON API; target Cloud Storage bucket (https://docs.cloud.google.com/storage/docs/creating-buckets) and folder structure (https://docs.cloud.google.com/storage/docs/create-folders) created, because the connector does not auto-create them; full path to bucket and folders must not exceed 255 characters (specific to the connector, more restrictive than Cloud Storage) |

### Custom transactions and authorization objects

| Item | Use |
|---|---|
| `/GOOG/SLT_SETTINGS` | Configure mass transfers; users with access can modify the settings of any configuration unless restricted |
| `/GOOG/REPLIC_VALID` | Replication Validation tool |
| `/GOOG/LOAD_SIMULATE` | Load Simulation tool (listed in the streaming data replication guide only) |
| `/GOOG/SLT_SETT_DISP` | Read-only access to the settings |
| `ZGOOG_MTID` | `Google BigQuery Settings Authorization` object from the transport; authorization groups per configuration |
| `ZSGC` | Custom authorization group assigned to `/GOOG/CLIENT_KEY` and `/GOOG/SERVIC_MAP` |
| `S_TABU_DIS` | SAP object that carries the `ZSGC` authorization (Activity `02` or `03`) |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-storage-write-api (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-streaming-api (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-gcs-file-replication (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/pubsub/topics/create (gcloud 593.0.0 help); none of the three source pages shows a command for creating the dead-letter topic.
- Not configuring a dead-letter topic can result in data loss that you cannot recover (source warning, CDC replication through Pub/Sub).
- The tables `/GOOG/CLIENT_KEY` and `/GOOG/SERVIC_MAP` hold the settings used to authenticate and connect to Google Cloud APIs; grant `ZSGC` access only to administrators who maintain them.
- The Cloud Storage guide says "Grant the role access to the custom transactions" without naming them; the Pub/Sub guide names `/GOOG/SLT_SETTINGS` and `/GOOG/REPLIC_VALID`, the streaming guide also `/GOOG/LOAD_SIMULATE`.
- SAP Note: the PDFs attached to [SAP Note 2652704](https://launchpad.support.sap.com/#/notes/2652704) (*Replicating Data Using SLT SDK - DMIS 2011 SP17, DMIS 2018 SP02.pdf* and *Replicating Data Using SLT SDK - DMIS 2011 SP15, SP16, DMIS 2018 SP00, SP01.pdf*) give further details; the interface might differ slightly depending on the SAP LT Replication Server version.
- Boundary: Pub/Sub topics and subscriptions are covered by the gcp-messaging-workflows skill; Cloud Storage buckets by gcp-storage.

## Related

- [replication-config-mass-transfer.md](./replication-config-mass-transfer.md)
- [replication-config-token-caching-and-validation.md](./replication-config-token-caching-and-validation.md)
