# languages/go

| Name | Description | Path |
|------|-------------|------|
| Introduction (Go) | Native Go package on Redis or PostgreSQL: installation, `Queue` / `Worker` basics, connection options, auto-pipelining, differences from Node.js, testing, limitations. | [introduction.md](./introduction.md) |
| Queues and Jobs | Adding jobs with BullMQ for Go: `JobOptions`, delayed and prioritized jobs, deduplication and queue operations. | [queues-and-jobs.md](./queues-and-jobs.md) |
| Workers | Processing jobs: concurrency, events, pausing, shutdown, cancellation, retries and backoff, rate limiting, manual fetching, `WorkerOptions`. | [workers.md](./workers.md) |
| Queue Events | Listening to the global events of a queue, custom events, trimming the event stream. | [queue-events.md](./queue-events.md) |
| Flows | Adding trees of parent and child jobs with `FlowProducer`, child results, failure options, children added at runtime. | [flows.md](./flows.md) |
| Job Schedulers | Repeating jobs on a cron pattern or at a fixed interval, custom repeat strategies, job templates. | [job-schedulers.md](./job-schedulers.md) |
| PostgreSQL | Running BullMQ for Go on PostgreSQL: options, migrations, connections and known issues. | [postgresql.md](./postgresql.md) |
