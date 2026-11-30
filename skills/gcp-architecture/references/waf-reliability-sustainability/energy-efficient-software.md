---
source: https://docs.cloud.google.com/architecture/framework/sustainability/energy-efficient-software
---

# Develop energy-efficient software

This principle in the sustainability pillar provides recommendations to write software that minimizes energy consumption and server load. Following best practices optimizes the energy used by AI, compute, storage, and network resources, and reduces the water requirements of data centers and the energy end-user devices consume. Sustainability considerations are integrated throughout the software lifecycle: design, development, deployment, maintenance, and archival.

## Signature / Usage

### Minimize computational work

Every unnecessary instruction, redundant loop, and extra feature consumes energy, time, and resources.

#### Write lean, focused code

- **Eliminate redundant logic and feature bloat**: write code that performs only the essential functions; avoid features that add computational overhead and complexity without measurable value to users.
- **Refactor**: regularly audit applications to identify unused features; remove or refactor them as appropriate.
- **Avoid unnecessary operations**: don't compute a value or run an action until the result is needed (for example lazy evaluation).
- **Prioritize code readability and reusability**: minimize duplication and follow the don't repeat yourself (DRY) principle, which can help reduce carbon emissions from software development and maintenance.

#### Use backend caching

A high cache-hit ratio "leads to an almost linear reduction in energy consumption per request".

- **Cache frequent data** in temporary, high-performance storage (for example an in-memory caching service like Memorystore), reducing database queries, disk I/O, and backend load.
- **Cache API responses** to avoid redundant and costly network calls.
- **Prioritize in-memory caching** (RAM) to eliminate slow disk I/O and complex database queries.
- **Select appropriate cache-write strategies**:
  - Write-through: data is written synchronously to the cache and the persistent store; this increases the likelihood of cache hits so the persistent store gets fewer energy-intensive reads.
  - Write-back (write-behind): data is written to the cache first and the database is updated asynchronously later; enhances write-heavy applications and reduces the immediate write load on slower databases.
- **Use smart eviction policies** (time to live (TTL), least recently used (LRU), least frequently used (LFU)) to remove stale or low-utility data.

### Use efficient algorithms and data structures

Appropriate algorithms and data structures minimize the CPU cycles and memory operations required, lowering energy consumption.

- **Choose algorithms for optimal time complexity**: prioritize algorithms achieving the result in the least time. Look beyond runtime metrics to theoretical complexity (for example merge sorting significantly reduces computational load and energy for large datasets compared with bubble sorting). Avoid redundant work by using built-in, optimized functions of the language or framework, often implemented in a lower-level, more energy-efficient language like C or C++.
- **Select data structures for efficiency**: optimize for search and retrieval (hash maps or hash sets enable near-constant time lookups, more energy-efficient than linearly searching an array); minimize memory footprint (reduced memory access leads to lower power consumption and lets you postpone resource upgrades); use specialized structures (for example a trie for rapid string-prefix searching, a priority queue when only the highest or lowest value is needed).

### Optimize compute and data operations

Treat CPU, memory, disk, and network as limited and shared resources.

- **Optimize CPU utilization and idle time**: prefer event-driven logic over polling or busy loops; don't force the CPU to constantly operate at its highest frequency, so idle systems can enter low-power states or sleep modes; use asynchronous processing so threads aren't locked during idle wait times.
- **Manage memory and disk I/O efficiently**: strict memory management (release unused memory proactively, avoid holding large objects longer than necessary); optimize disk I/O (use an intermediary memory buffer and write to persistent storage at fixed intervals or when the buffer reaches a certain size); batch operations (consolidate frequent small disk operations into fewer larger ones); use compression (for example decompressive transcoding for data stored in Cloud Storage).
- **Minimize network traffic**: minimize payload size (transfer only the data needed; avoid fetching or returning large JSON or XML structures when only a few fields are required); reduce round-trips (prefer HTTP/3 over HTTP/1.1, choose GraphQL over REST, use binary protocols, consolidate API calls); reducing network calls reduces energy consumption for both servers and end-user devices.

### Implement frontend optimization

Frontend optimization minimizes the data end users download and process, reducing load on end-user devices.

- **Minimization and compression**: remove unnecessary characters (whitespace, comments) from JavaScript, CSS, and HTML; compress and optimize images; automate with a CI/CD pipeline.
- **Lazy loading**: load images, videos, and non-critical assets only when needed, such as when they scroll into the viewport.
- **Smaller JavaScript bundles**: eliminate unused code using modern module bundlers and techniques like tree shaking, which results in smaller files that load faster and use fewer server resources.
- **Browser caching**: use HTTP caching headers so the browser stores static assets locally.
- **Efficient rendering**: avoid resource-intensive, frequent DOM manipulation; minimize rendering complexity and unnecessary re-rendering.
- **Lightweight design patterns**: where appropriate, prefer static sites or progressive web apps (PWAs), which load faster and require fewer server resources.
- **Accessibility and performance**: responsive, fast-loading sites are often more sustainable and accessible; an optimized, clutter-free design reduces the resources consumed when content is rendered, and websites optimized for performance and speed can help to drive higher revenue. The source cites the Deloitte and Google study "Milliseconds Make Millions": a 0.1-second (100ms) improvement in site speed leads to an 8.4% increase in conversions for retail sites and a 9.2% increase in average order value.

## Options / Props

| Focus area | Summary |
|------------|---------|
| Minimize computational work | Lean, focused code that eliminates redundant logic and avoids unnecessary computations or feature bloat |
| Use efficient algorithms and data structures | Time-efficient and memory-efficient choices that reduce CPU load and memory usage |
| Optimize compute and data operations | Efficient use of CPU, memory, disk I/O, and network (for example event-driven logic instead of busy loops) |
| Implement frontend optimization | Minimization, compression, and lazy-loading to reduce power consumed by end-user devices |

## Notes

- Google's ebook "Build Software Sustainably" (using AI to build software that minimizes environmental impact): https://cloud.google.com/resources/content/build-software-sustainably ; Memorystore docs: https://docs.cloud.google.com/memorystore/docs ; decompressive transcoding: https://docs.cloud.google.com/storage/docs/transcoding ; "Milliseconds Make Millions": https://www.thinkwithgoogle.com/_qs/documents/9757/Milliseconds_Make_Millions_report_hQYAbZJ.pdf#page=5
- The table in Options / Props summarizes the source's prose; the source has no such table.
- Source: https://docs.cloud.google.com/architecture/framework/sustainability/energy-efficient-software (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [sustainability.md](./sustainability.md)
- [optimize-resource-usage.md](./optimize-resource-usage.md)
- [optimize-storage.md](./optimize-storage.md)
