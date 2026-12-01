---
source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning
---

# Planning: SAP transactions, language support, licensing and support lifecycle

The SAP transactions used to configure replication with the BigQuery Connector for SAP, plus language support, licensing, and the support lifecycle statement of the planning guide for version 2.15(latest).

## Signature / Usage

### Transactions used to configure replication

When you configure replication you use several SAP transactions, including a custom transaction provided by Google Cloud (table below). When entering `/GOOG/SLT_SETTINGS` in SAP LT Replication Server you must add `/n` to escape the initial forward slash in the transaction name:

Snippet taken from https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-streaming-api:

```text
/n/GOOG/SLT_SETTINGS
```

### Language support

The connector supports replication configurations in English only: when you configure replication with the SAP transactions and the custom transaction provided by Google Cloud, use **English** as the logon language on the SAP logon screen. Background jobs running on SAP LT Replication Server can run in all languages that SAP SLT supports. Error messages from the connector are generated in English irrespective of the background job language.

### Licensing

The connector is made available as "Software" under the agreement governing your use of Google Cloud Platform, including the Service Specific Terms (https://cloud.google.com/terms/service-terms). You may not modify or distribute it without express written permission from Google. It is offered at no cost; your use of other "Software" and "Services" under the agreement, such as BigQuery, Pub/Sub, Pub/Sub API, Storage Write API (gRPC), the BigQuery streaming API and Cloud Storage, may incur a cost. The connector includes no license to SAP software, including SAP LT Replication Server; you must procure an appropriate license to SAP software separately.

### Support lifecycle

Google Cloud supports and maintains the latest major version of the connector for a period of at least 12 months following the publication of a notice of deprecation at the Release Notes page for SAP on Google Cloud (https://docs.cloud.google.com/sap/docs/release-notes), the prior major version.

## Options / Props

| Transaction | Purpose |
|---|---|
| `SM30` | Defines properties for connecting to Google Cloud, stored as a record in the custom configuration table `/GOOG/CLIENT_KEY`. When RFC destinations are used, some connection properties are stored in the custom configuration table `/GOOG/SERVIC_MAP` |
| `LTRC` | Defines the BigQuery Connector for SAP replication application and the mass transfer ID, among other properties |
| `SM59` | Defines RFC destinations that enable connecting to Google Cloud APIs and services such as BigQuery and IAM |
| `/GOOG/SLT_SETTINGS` | Defines properties for the target BigQuery dataset, table and fields, or the Cloud Storage bucket |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/bq-connector/latest/planning (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sap/docs/bq-connector/latest/config-with-bq-streaming-api (the planning source contains no fenced code).
- The version lifecycle table for BigQuery Connector for SAP (earlier than 2.0, 2.0 / 2.1) is on https://docs.cloud.google.com/sap/docs/sap-on-gc-versions and is covered by the sap-overview category of the gcp-sap skill.
- The planning guide also points to the Google Cloud Cortex Framework for solution accelerators for SAP data modeling in BigQuery (https://cloud.google.com/solutions/cortex).

## Related

- [overview-and-installation.md](./overview-and-installation.md)
- [planning-software-and-security.md](./planning-software-and-security.md)
- [planning-target-properties-and-data-types.md](./planning-target-properties-and-data-types.md)
