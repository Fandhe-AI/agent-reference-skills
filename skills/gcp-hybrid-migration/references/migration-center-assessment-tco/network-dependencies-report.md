---
source: https://docs.cloud.google.com/migration-center/docs/network-dependencies-report
---

# Network Dependencies Report and Visualization

The network dependencies report gives monthly aggregated data about the connections to your servers and databases, and how many times Migration Center observed each connection. Download it as CSV and analyze it in BigQuery with sample queries. Network dependency visualization (Preview) shows the same connection data as a graph. Collect data by running the discovery client for a period of time with syncing to Migration Center enabled; targets can be discovered assets, manually imported assets, or unknown assets external to your environment.

## Signature / Usage

### Generate the report

In the Google Cloud console go to **Create reports**, click **Network dependencies exports**, select groups, click **Export** twice (the dialog asks again); the report can take up to an hour. Then click **Download** for a specific report. Upload the CSV file to BigQuery before running queries.

### Identify assets with most connections

Replace `PROJECT` (project where you uploaded the CSV), `DATASET` and `TABLE`.

```sql
SELECT
 LocalVMName, SUM(ConnectionCount) as TotalCount
FROM
 PROJECT.DATASET.TABLE
GROUP BY ALL
ORDER BY TotalCount DESC
```

### Identify connections by graph's depth

Replace `MAIN_ASSET` with the asset name as a quoted string literal (for example `'my-vm'`) and `DEPTH` with a number. Depth 1 finds assets directly connected to the main asset; depth 2 also finds assets connected to those.

```sql
DECLARE
 local_vm_name STRING DEFAULT MAIN_ASSET;
DECLARE
 depth INT64 DEFAULT DEPTH;
CREATE TEMP FUNCTION
 recursiveConnections(localVmName STRING,
   connectionsArray ARRAY<STRING>,
   depth INT64)
 RETURNS STRING
 LANGUAGE js AS r"""
 const connections = connectionsArray.map(connection => connection.split('|||'))
   .filter(connectionTuple => connectionTuple[1] !== 'Unscanned Device');
 const connectedAssets = new Set([localVmName]);
 for (let i = 0; i < depth; i++) {
   const currentSet = new Set(connectedAssets);
   for (const connection of connections) {
     /* Look for connections where the asset is the local asset */
     if (currentSet.has(connection[0])) {
       connectedAssets.add(connection[1]);
     }
     /* Look for connections where the asset is the remote asset */
     if (currentSet.has(connection[1])) {
       connectedAssets.add(connection[0]);
     }
   }
 }
 connectedAssets.delete(localVmName);
 return Array.from(connectedAssets).sort().join(', ');
""";
SELECT
 local_vm_name AS LocalVMName,
 recursiveConnections(local_vm_name,
   ARRAY_AGG(CONCAT(LocalVMName, '|||', RemoteVMName)),
   depth) AS Connections
FROM
 PROJECT.DATASET.TABLE
```

### Identify unscanned assets in the network

An unscanned asset is a connection to a remote IP address not associated with any asset in the Migration Center inventory. Replace `IP_START` and `IP_END` with IPv4 addresses as quoted string literals (for example `'10.0.0.0'` and `'10.255.255.255'`).

```sql
CREATE TEMP FUNCTION
 ipBetween(value STRING,
   low STRING,
   high STRING) AS ( NET.IPV4_TO_INT64(NET.IP_FROM_STRING(value)) BETWEEN NET.IPV4_TO_INT64(NET.IP_FROM_STRING(low))
   AND NET.IPV4_TO_INT64(NET.IP_FROM_STRING(high)) );
SELECT
 STRING_AGG(LocalIP, ', ') AS LocalIPs,
 RemoteIP
FROM
 PROJECT.DATASET.TABLE
WHERE
 RemoteVMName = 'Unscanned Device'
 AND ipBetween(LocalIP,
   IP_START,
   IP_END)
 AND ipBetween(RemoteIP,
   IP_START,
   IP_END)
GROUP BY
 RemoteIP
```

### Visualize network dependencies (Preview)

- Reports: **Create reports** > **Network relations visualization** > **Groups** or **Servers** > select items > **Visualize**.
- Groups page: select one or more groups > **Visualize**.
- Assets page: select server assets > **Visualize**.

The graph shows server assets as nodes and connections as edges. Hover a node for node type, connected nodes, total inbound and outbound connections, and IP address; click it for **Network**, **Properties**, **Actions** and **Export** in the details pane.

## Options / Props

### Report columns used by the queries

| Column | Meaning |
|---|---|
| `LocalVMName`, `RemoteVMName` | Asset names; `Unscanned Device` marks an unknown remote |
| `LocalIP`, `RemoteIP`, `LocalPort`, `RemotePort`, `Protocol` | Connection endpoints |
| `ConnectionCount` | Number of times Migration Center observed the connection each month |
| `SampleRange`, `LocalAssetID`, `LocalGroups`, `LocalProcessName`, `RemoteAssetID`, `RemoteGroups` | Further columns in the sample output |

### Limits

| Item | Limit |
|---|---|
| Data retention | Up to six months, each connection aggregated by month |
| Report generation time | Up to an hour |
| Visualization | Up to 10 groups and 10,000 server assets in total (more may slow the graph) |
| Visualization scope | Server assets only |
| Data collection for the report | Discovery client only; OS scan method only (vSphere scan doesn't support network data collection) |

### Visualization filters

| Filter | Effect |
|---|---|
| Groups | Clear a group's checkbox to hide it |
| Network: Assets without network connections | Hide discovered assets with no observed traffic |
| Network: Unscanned devices | Hide connections to undiscovered devices |
| Network: Show connected assets | Show assets directly connected to matching assets |
| Asset details | Detected software, operating system, labels |

### Permissions for visualization

| Item | Value |
|---|---|
| Permissions | `migrationcenter.assets.list`, `migrationcenter.groups.list` |
| Role | Migration Center Viewer (`roles/migrationcenter.viewer`) |

## Notes

- Before creating the report, performance collection must work with the discovery client. The visualization also accepts data collected with the `mcdc` CLI.
- Network dependency visualization is Preview ("Pre-GA Offerings Terms"; features are available "as is" and might have limited support).
- BigQuery usage is billed according to BigQuery pricing; BigQuery itself is covered by `gcp-bigquery`.
- Omitted: the source's query "Filter connections by IP and port ranges" (it filters on `LocalPort` / `RemotePort` between `PORT_START` and `PORT_END` and on `LocalIP` / `RemoteIP` between `IP_START` and `IP_END`, using the same `ipBetween` function as the unscanned-assets query), the sample output tables of the queries and the Console steps for the visualization pages beyond the summary above.
- Adapted from the official docs: the source says to replace `MAIN_ASSET` with "The name of the asset" and `IP_START` / `IP_END` with IP addresses, but they replace values of `STRING` type (`DECLARE local_vm_name STRING DEFAULT MAIN_ASSET;`, `ipBetween(value STRING, low STRING, high STRING)`), so a name or address pasted without quotes is read as an identifier or fails to parse. GoogleSQL string defaults are quoted literals, as in `DECLARE target_word STRING DEFAULT 'methinks';` (`gcp-bigquery`). The text says to quote them; the queries are kept as the source writes them.
- Source: https://docs.cloud.google.com/migration-center/docs/network-dependencies-report (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/visualize-network-dependencies (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [discovery-client-offline-export.md](./discovery-client-offline-export.md)
- [view-and-understand-insights.md](./view-and-understand-insights.md)
