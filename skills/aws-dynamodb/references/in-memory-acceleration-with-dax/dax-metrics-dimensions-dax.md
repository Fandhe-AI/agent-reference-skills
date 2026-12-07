---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-metrics-dimensions-dax.html
---

# Viewing DAX metrics and dimensions

## Signature / Usage

 When you interact with Amazon DynamoDB, it sends metrics and dimensions to Amazon CloudWatch. You can use the following procedures to view the metrics for DynamoDB Accelerator (DAX).

**To view metrics (console)**

 Metrics are grouped first by the service namespace, and then by the various dimension combinations within each namespace.

1. Open the CloudWatch console at [https://console.aws.amazon.com/cloudwatch/](https://console.aws.amazon.com/cloudwatch/).

1. In the navigation pane, choose **Metrics**.

1. Select the **DAX** namespace.

**To view metrics (AWS CLI)**
- At a command prompt, use the following command.

  Adapted (not in the official docs): the list number in front of the command is removed.

  ```
  aws cloudwatch list-metrics --namespace "AWS/DAX"
  ```

### DAX metrics and dimensions

 The following sections contain the metrics and dimensions that DAX sends to CloudWatch.

#### DAX Metrics

The following metrics are available from DAX. DAX sends metrics to CloudWatch only when they have a non-zero value.

> [!NOTE]
> CloudWatch aggregates the following DAX metrics at one-minute intervals:
> `CPUUtilization`
> `CacheMemoryUtilization`
> `NetworkBytesIn`
> `NetworkBytesOut`
> `BaselineNetworkBytesInUtilization`
> `BaselineNetworkBytesOutUtilization`
> `NetworkPacketsIn`
> `NetworkPacketsOut`
> `GetItemRequestCount`
> `BatchGetItemRequestCount`
> `BatchWriteItemRequestCount`
> `DeleteItemRequestCount`
> `PutItemRequestCount`
> `UpdateItemRequestCount`
> `TransactWriteItemsCount`
> `TransactGetItemsCount`
> `ItemCacheHits`
> `ItemCacheMisses`
> `QueryCacheHits`
> `QueryCacheMisses`
> `ScanCacheHits`
> `ScanCacheMisses`
> `TotalRequestCount`
> `ErrorRequestCount`
> `FaultRequestCount`
> `FailedRequestCount`
> `QueryRequestCount`
> `ScanRequestCount`
> `ClientConnections`
> `EstimatedDbSize`
> `EvictedSize`
> `CPUCreditUsage`
> `CPUCreditBalance`
> `CPUSurplusCreditBalance`
> `CPUSurplusCreditsCharged`

Not all statistics, such as `Average` or `Sum`, are applicable for every metric. However, all of these values are available through the DAX console, or by using the CloudWatch console, AWS CLI, or AWS SDKs for all metrics. In the following table, each metric has a list of valid statistics that are applicable to that metric.

> [!NOTE]
> The `CPUCreditUsage`, `CPUCreditBalance`, `CPUSurplusCreditBalance`, and `CPUSurplusCreditsCharged` metrics are available only for T3 nodes.

#### Dimensions for DAX Metrics

The metrics for DAX are qualified by the values for the account, cluster ID, or cluster ID and node ID combination. You can use the CloudWatch console to retrieve DAX data along any of the dimensions in the following table.

### Monitoring with Amazon CloudWatch

 You can monitor DynamoDB Accelerator (DAX) using Amazon CloudWatch, which collects and processes raw data from DAX into readable, near real-time metrics. These statistics are recorded for a period of two weeks. You can then access historical information for a better perspective on how your web application or service is performing. By default, DAX metric data is sent to CloudWatch automatically. For more information, see [What Is Amazon CloudWatch?](https://docs.aws.amazon.com/AmazonCloudWatch/latest/DeveloperGuide/WhatIsCloudWatch.html) in the *Amazon CloudWatch User Guide*.

#### How do I use DAX metrics?

 The metrics reported by DAX provide information that you can analyze in different ways. The following list shows some common uses for the metrics. These are suggestions to get you started, and not a comprehensive list.

## Options / Props

### DAX Metrics

| Metric | Description |
| --- | --- |
| CPUUtilization | The percentage of CPU utilization of the node or cluster.<br />Units: `Percent`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average`  |
| CacheMemoryUtilization | The percentage of available cache memory that is in use by the item cache and query cache on the node or cluster. Cached data starts to be evicted prior to memory utilization reaching 100% (see `EvictedSize` metric). If `CacheMemoryUtilization` reaches 100% on any node, write requests will be throttled and you should consider switching to a cluster with a larger node type.<br />Units: `Percent`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average`  |
| NetworkBytesIn | The number of bytes received on all network interfaces by the node or cluster.<br />Units: `Bytes`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average`  |
| NetworkBytesOut | The number of bytes sent out on all network interfaces by the node or cluster. This metric identifies the volume of outgoing traffic in terms of the number of bytes on a single node or cluster.<br />Units: `Bytes`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average`  |
| BaselineNetworkBytesInUtilization | The percentage of the consumed baseline network bandwidth at a given time for ingress traffic. For reference, 50% means half of the available network bandwidth for ingress traffic is being used.<br />Units: `Percent`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| BaselineNetworkBytesOutUtilization | The percentage of the consumed baseline network bandwidth at a given time for egress traffic. For reference, 50% means half of the available network bandwidth for egress traffic is being used.<br />Units: `Percent`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| NetworkPacketsIn | The number of packets received on all network interfaces by the node or cluster.<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average`  |
| NetworkPacketsOut | The number of packets sent out on all network interfaces by the node or cluster. This metric identifies the volume of outgoing traffic in terms of the number of packets on a single node or cluster.<br />Units: `Count`<br />Valid Statistics: +  `Minimum` <br />+  `Maximum` <br />+  `Average`  |
| GetItemRequestCount | The number of `GetItem` requests handled by the node or cluster.<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| BatchGetItemRequestCount | The number of `BatchGetItem` requests handled by the node or cluster.<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| BatchWriteItemRequestCount | The number of `BatchWriteItem` requests handled by the node or cluster.<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| DeleteItemRequestCount | The number of `DeleteItem` requests handled by the node or cluster.<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| PutItemRequestCount | The number of `PutItem` requests handled by the node or cluster.<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| UpdateItemRequestCount | The number of `UpdateItem` requests handled by the node or cluster.<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| TransactWriteItemsCount | The number of `TransactWriteItems` requests handled by the node or cluster.<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| TransactGetItemsCount | The number of `TransactGetItems` requests handled by the node or cluster.<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| ItemCacheHits | The number of times an item was returned from the cache by the node or cluster.<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| ItemCacheMisses | The number of times an item was not in the node or cluster cache, and had to be retrieved from DynamoDB.<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| QueryCacheHits | The number of times a query result was returned from the node or cluster cache.<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| QueryCacheMisses | The number of times a query result was not in the node or cluster cache, and had to be retrieved from DynamoDB.<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| ScanCacheHits | The number of times a scan result was returned from the node or cluster cache.<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| ScanCacheMisses | The number of times a scan result was not in the node or cluster cache, and had to be retrieved from DynamoDB.<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| TotalRequestCount | Total number of requests handled by the node or cluster.<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| ErrorRequestCount | Total number of requests that resulted in a user error reported by the node or cluster. Requests that were throttled by the node or cluster are included.<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| ThrottledRequestCount | Total number of requests throttled by the node or cluster. Requests that were throttled by DynamoDB are not included, and can be monitored using [DynamoDB Metrics](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/metrics-dimensions.html).<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| FaultRequestCount | Total number of requests that resulted in an internal error reported by the node or cluster.<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| FailedRequestCount | Total number of requests that resulted in an error reported by the node or cluster.<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| QueryRequestCount | The number of query requests handled by the node or cluster.<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| ScanRequestCount | The number of scan requests handled by the node or cluster.<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| ClientConnections | The number of simultaneous connections made by clients to the node or cluster.<br />Units: `Count`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| EstimatedDbSize | An approximation of the amount of data cached in the item cache and the query cache by the node or cluster.<br />Units: `Bytes`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average`  |
| EvictedSize | The amount of data that was evicted by the node or cluster to make room for newly requested data. If the miss rate goes up, and you see this metric also growing, it probably means that your working set has increased. You should consider switching to a cluster with a larger node type.<br />Units: `Bytes`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `Sum`  |
| CPUCreditUsage | The number of CPU credits spent by the node for CPU utilization. One CPU credit equals one vCPU running at 100% utilization for one minute or an equivalent combination of vCPUs, utilization, and time (for example, one vCPU running at 50% utilization for two minutes or two vCPUs running at 25% utilization for two minutes).<br />CPU credit metrics are available at a five-minute frequency only. If you specify a period greater than five minutes, use the `Sum` statistic instead of the `Average`.<br />Units: `Credits (vCPU-minutes)`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| CPUCreditBalance | The number of earned CPU credits that a node has accrued since it was launched or started.<br />Credits are accrued in the credit balance after they are earned, and removed from the credit balance when they are spent. The credit balance has a maximum limit, determined by the DAX node size. After the limit is reached, any new credits that are earned are discarded.<br />The credits in the `CPUCreditBalance` are available for the node to spend to burst beyond its baseline CPU utilization.<br />Units: `Credits (vCPU-minutes)`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| CPUSurplusCreditBalance | The number of surplus credits that have been spent by a DAX node when its `CPUCreditBalance` value is zero.<br />The `CPUSurplusCreditBalance` value is paid down by earned CPU credits. If the number of surplus credits exceeds the maximum number of credits that the node can earn in a 24-hour period, the spent surplus credits above the maximum incur an additional charge.<br />Units: `Credits (vCPU-minutes)`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |
| CPUSurplusCreditsCharged | The number of spent surplus credits that are not paid down by earned CPU credits, and which thus incur an additional charge.<br />Spent surplus credits are charged when the spent surplus credits exceed the maximum number of credits that the node can earn in a 24-hour period. Spent surplus credits above the maximum are charged at the end of the hour or when the node is terminated.<br />Units: `Credits (vCPU-minutes)`<br />Valid Statistics:+  `Minimum` <br />+  `Maximum` <br />+  `Average` <br />+  `SampleCount` <br />+  `Sum`  |

### Dimensions for DAX Metrics

|  Dimension  |  CloudWatch Metric Namespace  |  Description  |
| --- | --- | --- |
|  Account  |  DAX Metrics  | Provides aggregated statistics across all nodes in an account. |
|  ClusterId  |  Cluster Metrics  | Limits the data to a cluster.  |
|  ClusterId, NodeId  |  ClusterId, NodeId  | Limits the data to a node within a cluster.  |

### How do I use DAX metrics?

|   How Can I?   |   Relevant Metrics   |
| --- | --- |
|  Determine if any system errors occurred  |  Monitor `FaultRequestCount` to determine if any requests resulted in an HTTP 500 (server error) code. This can indicate a DAX internal service error or an HTTP 500 in the underlying table's [SystemErrors metric](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/metrics-dimensions.html).  |
|  Determine if any user errors occurred  |  Monitor `ErrorRequestCount` to determine if any requests resulted in an HTTP 400 (client error) code. If you see the error count growing, you might want to investigate and make sure you are sending correct client requests.  |
|  Determine if any cache misses occurred  |  Monitor `ItemCacheMisses` to determine the number of times an item was not found in the cache, and `QueryCacheMisses` and `ScanCacheMisses` to determine the number of times a query or scan result was not found in the cache.  |
|  Monitor cache hit rates  |  Use [CloudWatch Metric Math](http://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/using-metric-math.html) to define a cache hit rate metric using math expressions. <br /> For example, for the item cache, you can use the expression m1/SUM([m1, m2])\*100, where m1 is the `ItemCacheHits` metric and m2 is the `ItemCacheMisses` metric for your cluster. For the query and scan caches, you can follow the same pattern using the corresponding query and scan cache metric.  |

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-metrics-dimensions-dax.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-metrics-dimensions-dax.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-monitoring-cloudwatch.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-monitoring-cloudwatch.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Monitoring with Amazon CloudWatch" (decision 2026-12-02).
- Omitted: the "Topics" link list (the category README lists the pages) of the source page.
- Adapted (not in the official docs): the source fence of the AWS CLI step reads `1. aws cloudwatch list-metrics --namespace "AWS/DAX"`; the `1. ` list number is not part of the command and would make the shell run `1.` as the command, so it is removed.

## Related

- [in-memory-acceleration-with-dax](./README.md)
- [dax-monitoring-automated-manual](./dax-monitoring-automated-manual.md)
