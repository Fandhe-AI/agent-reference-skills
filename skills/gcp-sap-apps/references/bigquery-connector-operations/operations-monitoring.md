---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations
---

# Monitoring the data path and dead-letter topic

Monitoring points along the path from the SAP data source to the target BigQuery table, the SAP transactions for diagnosing the application layer, and PromQL queries for monitoring a Pub/Sub dead-letter topic subscription.

## Signature / Usage

### Monitoring points

You can monitor: infrastructure (network, hardware, operating system), the SAP database layer, the SAP application layer, the BigQuery Connector for SAP, BigQuery, Pub/Sub and Cloud Storage.

- **Infrastructure:** on Google Cloud, install the Ops Agent on host VMs for advanced monitoring and logging; it sends data to Cloud Monitoring. For systems not on Google Cloud you can get server information from SAP transactions such as `ST06`.
- **Database layer:** use standard SAP transaction codes. `DBACOCKPIT` is the most common and also provides detailed logs for troubleshooting. For SAP HANA you can use SAP HANA Studio (installable on any frontend machine). When troubleshooting performance, check in the source database: Expensive SQL Statements, Locks, Load history, Indexes, Processes.
- **Application layer:** standard SAP monitoring and troubleshooting tools apply because the connector runs in the application layer. For larger landscapes you can use SAP Solution Manager as a central monitoring tool.
- **Pub/Sub:** use Cloud Monitoring; each metric has resource type `pubsub_topic` or `pubsub_subscription` plus labels. MQL remains usable for existing configurations, but the source recommends PromQL for new queries.
- **BigQuery:** use Cloud Monitoring; resource types are `bigquery_dataset`, `bigquery_project` or `global`; build queries with MQL by using resource types and labels.

### Monitor the dead-letter topic

Set up a subscription to the dead-letter topic that you defined in the mass transfer configuration, then monitor that subscription with resource type `pubsub_subscription`. Replace `DEAD_LETTER_TOPIC_SUBSCRIPTION_ID` with your subscription ID.

Count of messages forwarded to the dead-letter topic (the most crucial metric). Replace `BIGQUERY_SUBSCRIPTION_ID` with the BigQuery subscription that forwards failed messages to the dead-letter topic:

Adapted (not in the official docs): `subscription_dead_letter_message_count` counts messages that a subscription forwards to its dead-letter topic, so it is queried on the source BigQuery subscription (`BIGQUERY_SUBSCRIPTION_ID`) instead of the source's `DEAD_LETTER_TOPIC_SUBSCRIPTION_ID`; the other queries stay on the dead-letter topic's subscription.

```text
sum(rate(pubsub_googleapis_com:subscription_dead_letter_message_count{subscription_id="BIGQUERY_SUBSCRIPTION_ID"}[5m]))
```

Number of unacknowledged messages (a persistently high or increasing number needs attention):

```text
pubsub_googleapis_com:subscription_num_unacked_messages{subscription_id="DEAD_LETTER_TOPIC_SUBSCRIPTION_ID"}
```

Age of the oldest unacknowledged message (a rising value is a growing backlog of failed messages):

```text
pubsub_googleapis_com:subscription_oldest_unacked_message_age{subscription_id="DEAD_LETTER_TOPIC_SUBSCRIPTION_ID"}
```

Backlog size in bytes:

```text
pubsub_googleapis_com:subscription_backlog_bytes{subscription_id="DEAD_LETTER_TOPIC_SUBSCRIPTION_ID"}
```

## Options / Props

### SAP transactions for the application layer

| Purpose | Transaction |
|---|---|
| SLT configuration status | `LTRC` |
| SLT errors and logs | `LTRO` and `SLG1` |
| Internet Communication Manager (HTTP and HTTPS calls) | `SMICM` |
| Security and certificates | `STRUST` |
| SAP transports | `STMS` |
| RFC connections | `SM59` |
| OS command | `SM69` |
| Package check | `SE80` |
| Authorization checks | `SU53` |
| Background jobs | `SM37` |
| System logs | `SM21` |

### Dead-letter topic best practices

| Practice | Description |
|---|---|
| Create dedicated alerts | Alert on increases in `pubsub_googleapis_com:subscription_num_unacked_messages` or `pubsub_googleapis_com:subscription_oldest_unacked_message_age` on the dead-letter subscription |
| Dashboard | Create a dedicated Monitoring dashboard for the health of the dead-letter topic across the project |
| Human intervention | Messages in the dead-letter topic often need manual inspection to find the root cause (malformed data, application bugs, external service outages) |
| Automated reprocessing (with caution) | For predictable failures, processes such as Cloud Run functions or Dataflow jobs can consume, fix and re-publish messages to the original topic; handle with extreme care to avoid infinite loops |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/operations (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- The PromQL queries are indented code blocks in the source and are copied as given; the source gives no further labels or thresholds.
- Links in the source: Ops Agent overview https://docs.cloud.google.com/monitoring/agent/ops-agent; Cloud Monitoring https://docs.cloud.google.com/monitoring/docs; MQL https://docs.cloud.google.com/monitoring/mql; PromQL https://docs.cloud.google.com/monitoring/promql; SAP Solution Manager https://help.sap.com/viewer/c3c5ec585ee248228ddb6c3f08073ea9/LATEST/en-US/b80ac35796fa0e2be10000000a441470.html.
- Boundary: Cloud Monitoring, Ops Agent and alerting are covered by the gcp-observability skill; Pub/Sub dead-letter topics by gcp-messaging-workflows; Cloud Run functions and Dataflow by gcp-run and gcp-data-pipelines.
- Corrected from the official docs: the source queries `subscription_dead_letter_message_count` on the dead-letter topic's subscription; the metric is reported for the subscription that forwards messages to the dead-letter topic (see the Pub/Sub dead-letter topic monitoring in the gcp-messaging-workflows skill), so the query above uses the BigQuery subscription.

## Related

- [operations-performance-tuning.md](./operations-performance-tuning.md)
- [operations-transport-and-updates.md](./operations-transport-and-updates.md)
- Troubleshooting (category `bigquery-connector-troubleshooting`): https://docs.cloud.google.com/sap/docs/bq-connector/latest/troubleshooting
