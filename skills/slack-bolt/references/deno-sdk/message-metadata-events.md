---
source: https://docs.slack.dev/tools/deno-slack-sdk/guides/integrating-message-metadata-events
---

# Message metadata events

Custom message metadata event types, defined with `DefineEvent`, are validated by Slack and can trigger workflows.

## Signature / Usage

Define the event type:

```javascript
// event_types/incident.ts
import { DefineEvent, Schema } from "deno-slack-sdk/mod.ts";

const IncidentEvent = DefineEvent({
  name: "my_incident_event",
  title: "Incident",
  type: Schema.types.object,
  properties: {
    id: { type: Schema.types.string },
    title: { type: Schema.types.string },
    summary: { type: Schema.types.string },
    severity: { type: Schema.types.string },
    date_created: { type: Schema.types.number },
  },
  required: ["id", "title", "summary", "severity"],
  // Set this to false to force the validation to catch any additional properties
  additionalProperties: false,
});

export default IncidentEvent;
```

Register it in the manifest (excerpt of `Manifest`; `IncidentEvent` is imported from the event type file):

```javascript
  events: [IncidentEvent], // Our custom event type
```

Post it from a workflow step (excerpt; `MyWorkflow`, `IncidentEvent`, and `Schema` are defined or imported elsewhere):

```javascript
MyWorkflow.addStep(Schema.slack.functions.SendMessage, {
  channel_id: MyWorkflow.inputs.channel_id,
  message: "We have an incident!",
  metadata: {
    // Our custom event type
    event_type: IncidentEvent,
    event_payload: {
      id: MyWorkflow.inputs.incident_id,
      title: MyWorkflow.inputs.incident_title,
      summary: MyWorkflow.inputs.incident_summary,
      severity: MyWorkflow.inputs.incident_severity,
      // This isn't required, so it doesn't need to exist to pass validation
      date_created: MyWorkflow.inputs.incident_date,
    },
  },
});
```

Trigger on it (excerpt: the `event` property of an event trigger definition; `IncidentEvent` is imported from the event type file):

```javascript
  event: {
    event_type: "slack#/events/message_metadata_posted",
    // Our custom event type
    metadata_event_type: IncidentEvent,
    // The channel we're watching for message metadata being posted
    channel_ids: ["C123ABC456"],
  },
```

## Notes

- `type` is `Schema.types.object` or a custom type (import that type in the manifest).
- When a posted `event_type` matches a manifest event name, Slack validates required fields. On failure the message is still posted, without metadata, and the response carries a warning.
- `client.chat.postMessage` accepts the same `metadata` object from a custom function.
- Listening requires the `metadata.message:read` bot scope.
- Source inconsistency: the trigger maps `incident_date` from `event_payload.incident_date`, but the posted payload key is `date_created`.

## Related

- [Event triggers](./event-triggers.md)
- [Data types and custom types](./types.md)
- [App manifest](./app-manifest.md)
