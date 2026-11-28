---
source: https://docs.cloud.google.com/transcoder/docs/how-to/create-pub-sub
---

# Transcoder API Pub/Sub Job Status Notifications

Configure a Pub/Sub topic that receives job status updates from the Transcoder API. Status is reported once a job fails or finishes successfully; no other state changes are reported.

## Signature / Usage

### Configure job status updates

1. Create a Pub/Sub topic if you do not have one.
2. Configure the `pubsubDestination` field in the job configuration:

```json
{
  "config": {
    "pubsubDestination": {
      "topic": "projects/PROJECT_ID/topics/my-topic-id"
    }
  }
}
```

3. Create a job to enable the Google-managed Transcoder service account.
4. Find the `service-PROJECT_NUMBER@gcp-sa-transcoder.iam.gserviceaccount.com` service account in the Google Cloud console (IAM page, select **Include Google-provided role grants**), where `PROJECT_NUMBER` is the project number of the project in which you enabled the Transcoder API.
5. Make sure the service account has the `pubsub.topics.publish` permission enabled.

### Job status message format

Job status is reported using the `JobResult` message format.

```text
Resource PubSubMessage
{
  job: {
    object (JobResult)
  }
}

JobResult
{
  name: string;
  state: string;
  error: {
    object (Status)
  }
}
```

## Notes

- Source: https://docs.cloud.google.com/transcoder/docs/how-to/create-pub-sub (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- The source labels the message-format block `json`, but its content is pseudo-code (unquoted keys, type names), so it is shown in a `text` fence unchanged.
- The source links to the `JobConfig.pubsub_destination` REST reference, job state (`processingstate`), job status, and the troubleshooting page for job errors.
- Pub/Sub itself is covered by `gcp-messaging-workflows`.

## Related

- [access-control.md](./access-control.md)
- [transcode-video.md](./transcode-video.md)
- [overview.md](./overview.md)
