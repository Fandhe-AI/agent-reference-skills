---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-config-considerations.html
---

# Configuring your DAX cluster

## Signature / Usage

The DAX cluster is a managed cluster, but you can adjust its configurations to fit your application requirements. Because of its close integration with DynamoDB API operations, you should consider the following aspects when integrating your application with DAX.

### DAX pricing

The cost of a cluster depends on the number and size of [nodes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.concepts.cluster.html#DAX.concepts.nodes) it has provisioned. Every node is billed for each hour it runs in the cluster. For more information, see [Amazon DynamoDB pricing](https://aws.amazon.com/dynamodb/pricing/).

Cache hits don't incur DynamoDB cost, but impact DAX cluster resources. Cache misses incur DynamoDB read costs and require DAX resources. Writes incur DynamoDB write costs and impact DAX cluster resources to proxy the write.

### Item cache and query cache

DAX maintains an [item cache](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.concepts.html#DAX.concepts.item-cache) and a [query cache](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.concepts.html#DAX.concepts.query-cache). Understanding the differences between these caches can help you determine the performance and consistency characteristics they offer to your application.

### Selecting TTL setting for the caches

TTL determines the period for which data is stored in the cache before it becomes stale. After this period, the data is automatically refreshed on the next request. Choosing the right TTL setting for your DAX caches involves balancing between the optimization of application performance and consistency of data. Because there doesn't exist a universal TTL setting that works for all applications, the optimal TTL setting varies based on your application's specific characteristics and requirements. We recommend that you start with a conservative TTL setting using this prescriptive guidance. Then, iteratively adjust your TTL setting based on your application's performance data and insights.

DAX maintains a least recently used (LRU) list for the item cache. The LRU list tracks when items are first written to or last read from the cache. When the DAX node memory is full, DAX evicts older items even if they haven't expired yet to make room for new items. The LRU algorithm is always enabled and not user-configurable.

To set a TTL duration that works for your applications, consider the following points:

#### Understand your data access patterns

- **Read-heavy workloads** – For applications with read-heavy workloads and infrequent data updates, set a longer TTL duration to reduce the number of cache misses. A longer TTL duration also reduces the need to access the underlying DynamoDB table.
- **Write-heavy workloads** – For applications with frequent updates that aren't written through DAX, set a shorter TTL duration to ensure the cache stays consistent with the database. A shorter TTL duration also reduces the risk of serving stale data.

#### Evaluate your application's performance requirements

- **Latency sensitivity** – If your application requires low latency over data freshness, use a longer TTL duration. A longer TTL duration maximizes cache hits, which reduces average read latency.
- **Throughput and scalability** – A longer TTL duration reduces load on DynamoDB tables and improves throughput and scalability. However, you should balance this with the need for up-to-date data.

#### Analyze cache eviction and memory usage

- **Cache memory limits** – Monitor your DAX cluster's memory usage. A longer TTL duration can store more data in the cache, which might reach memory limits and lead to LRU-based evictions.

#### Use metrics and monitoring to adjust TTL

Regularly review [metrics](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-metrics-dimensions-dax.html#dax-metrics-dimensions), for example, cache hits and misses, and CPU and memory utilization. Adjust your TTL setting based on these metrics to find an optimal balance between performance and data freshness. If cache misses are high and memory utilization is low, increase the TTL duration to increase the cache hit rate.

#### Consider business requirements and compliance

Data retention policies might dictate the maximum TTL duration you can set for sensitive or personal information.

#### Cache behavior if you set TTL to zero

If you set TTL to 0, the item cache and query cache present the following behaviors:
- **Item cache** – Items in the cache are refeshed only when an LRU eviction or a write-through operation occurs.
- **Query cache** – Query responses aren't cached.

### Caching multiple tables with a DAX cluster

For workloads with multiple small DynamoDB tables that don't need individual caches, a single DAX cluster caches requests for these tables. This provides more flexible and efficient use of DAX, particularly for applications that access multiple tables and require high-performance reads.

Similar to the DynamoDB [data plane](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.API.html#HowItWorks.API.DataPlane) APIs, DAX requests require a table name. If you use multiple tables in the same DAX cluster, you don't need any specific configuration. However, you must make sure that the cluster's security permissions allow access to all cached tables.

#### Considerations for using DAX with multiple tables

When you use DAX with multiple DynamoDB tables, you should consider the following points:
- **Memory management** – When you use DAX with multiple tables, you should consider the total size of your working data set. All the tables in your data set will share the same memory space of the node type you selected.
- **Resource allocation** – The DAX cluster's resources are shared among all the cached tables. However, a high-traffic table can cause eviction of data from the neighboring smaller tables.
- **Economies of scale** – Group smaller resources into a larger DAX cluster for averaging out traffic to a steadier pattern. For the total number of read resources that the DAX cluster requires, it's also economical to have three or more nodes. This also increases the availability of all the cached tables in the cluster.

### Data replication in DAX and DynamoDB global tables

DAX is a Region-based service, so a cluster is only aware of the traffic within its AWS Region. Global tables write around the cache when they replicate data from another Region.

A longer TTL duration can cause stale data to remain in your secondary Region for longer than in the primary Region. This can result in cache misses in the local cache of the secondary Region.

### DAX Region availability

Not all Regions that support DynamoDB tables support deploying DAX clusters. If your application requires low read latency through DAX, first review the list of [Regions that support DAX](https://docs.aws.amazon.com/general/latest/gr/ddb.html#ddb_region). Then, select a Region for your DynamoDB table.

### DAX caching behavior

DAX performs metadata and negative caching. Understanding these caching behaviors will help you effectively manage attribute metadata of cached items and negative cache entries.
- **Metadata caching** – DAX clusters indefinitely maintain metadata about the attribute names of cached items. This metadata persists even after the item expires or is evicted from the cache.

  Over time, applications that use unbounded number of attribute names can cause memory exhaustion in the DAX cluster. This limitation applies only to top-level attribute names, but not to the nested attribute names. Examples of unbounded attribute names include timestamps, UUIDs, and session IDs. Although you can use timestamps and session IDs as attribute values, we recommend to use shorter and more predictable attribute names.
- **Negative caching** – If a cache miss occurs and the read from a DynamoDB table yields no matching items, DAX adds a negative cache entry in the respective item or query cache. A negative cache entry remains in the DAX item cache until its item TTL has expired, its LRU is invoked, or the item is modified using `PutItem`, `UpdateItem`, or `DeleteItem`. Subsequent `Query` or `Scan` requests yield the same (empty) result set, until the TTL for that result set has expired. DAX continues to return this negative cache entry for future requests.

  If the negative caching behavior doesn't fit your application pattern, read the DynamoDB table directly when DAX returns an empty result. We also recommend that you set a lower TTL cache duration to avoid long-lasting empty results in the cache and improve consistency with the table.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.cluster-management.html

```
aws dax update-parameter-group \
    --parameter-group-name custom-ttl \
    --parameter-name-values "ParameterName=record-ttl-millis,ParameterValue=600000"
```

## Options / Props

### Item cache and query cache

| Cache characteristic | Item cache | Query cache | 
| --- | --- | --- | 
| Purpose | Stores the results of [GetItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_GetItem.html) and [BatchGetItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_BatchGetItem.html) API operations. | Stores the results of [Query](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_Query.html) and [Scan](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_Scan.html) API operations. These operations can return multiple items based on query conditions instead of specific item keys. | 
| Access Type | Uses key-based access.<br />When an application requests data using `GetItem` or `BatchGetItem`, DAX first checks the item cache using the primary key of the requested items. If the item is cached and unexpired, DAX returns it immediately without accessing the DynamoDB table. | Uses parameter-based access.<br />DAX caches the result set of `Query` and `Scan` API operations. DAX serves subsequent requests with the same parameters that include the same query conditions, table, index, from the cache. This significantly reduces response times and DynamoDB read throughput consumption. | 
| Cache Invalidation | DAX automatically replicates updated items into the item cache of the nodes in the DAX cluster in the following scenarios:<br />- You write an item update through the cache. <br />- Read an updated item version from the table.  | The query cache is more challenging to invalidate than the item cache. Item updates might not directly map to cached queries or scans. You must carefully tune the query cache TTL to maintain data consistency. Writes through DAX or base table aren't reflected in query cache until the TTL expires the previously cached response and DAX performs a new query against DynamoDB. | 
| Global secondary index | Because the GetItem API operation isn't supported on local secondary indexes or global secondary indexes, the item cache only caches reads from the base table. | Query cache caches queries against both tables and indexes. | 

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-config-considerations.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-config-considerations.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: the "Topics" link list (the category README lists the pages) of the source page.
- Omitted: the images of the source page (diagrams and screenshots; the alt text is not reproduced).
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.cluster-management.html (retrieved 2026-12-02): the page covers the TTL settings of the item cache and the query cache, and the donor snippet sets the item cache TTL in a DAX parameter group.
- Corrected from the official docs: the source says "This entry remains until the cache TTL duration expires or a write-through occurs."; https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.consistency.html (retrieved 2026-12-02) shows "A negative cache entry remains in the DAX item cache until its item TTL has expired, its LRU is invoked, or the item is modified using `PutItem`, `UpdateItem`, or `DeleteItem`. Subsequent `Query` or `Scan` requests yield the same (empty) result set, until the TTL for that result set has expired."
- Corrected from the official docs: the source says "scenarios:+  You write an item update through the cache. <br />+  Read"; the list markers inside the Cache Invalidation cell were moved after `<br />` so that the two scenarios render as separate items (layout only, no wording change).
- Omitted: the paragraph "The following diagram shows data replication occurring at the global table level in the source Region A. ..." that describes the omitted diagram.

## Related

- [dax-deploy-cluster](./dax-deploy-cluster.md)
- [dax-cluster-sizing](./dax-cluster-sizing.md)
- [best-practices](./README.md)
