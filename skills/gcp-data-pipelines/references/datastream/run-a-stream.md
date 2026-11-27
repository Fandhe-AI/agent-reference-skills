---
source: https://docs.cloud.google.com/datastream/docs/run-a-stream
---

# Run a Datastream stream

After creating a stream you can start it to begin transferring data, pause it to stop transfer temporarily, and resume it to continue replication.

## Signature / Usage

### Change a stream's state with gcloud

```bash
gcloud datastream streams update STREAM --location=us-central1 \
  --state=RUNNING --update-mask=state
```

### Stream state transitions (Console)

- **Start**: the status changes from `Not started` to `Starting` to `Running`. It takes about 30 seconds for the stream to start running; background resources need to start first. Starting lets Datastream transfer data, schemas and tables from the source database to the destination.
- **Pause**: the status changes from `Running` to `Draining` (emptying the stream so that it doesn't contain any data), then from `Draining` to `Paused`.
- **Resume**: the status changes from `Paused` to `Running`.

## Notes

- While paused, Datastream doesn't pull new data from the source, but some data may continue to be written to the destination as data "in flight" continues to flow.
- Pausing can require the source database to retain data until you resume, and its retention period may be limited. If the stream is paused longer than the source retention period and then resumed, the stream can fail; then delete the stream, create a new one and start it. Deleting a stream is destructive; try this in a disposable project first.
- The source shows only Console steps. The gcloud 593.0.0 help describes `--state` as "Stream state, can be set to: "RUNNING" or "PAUSED"."
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/datastream/streams/update (gcloud 593.0.0 help)
- Source: https://docs.cloud.google.com/datastream/docs/run-a-stream (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-a-stream.md](./create-a-stream.md)
- [sources-mysql.md](./sources-mysql.md)
