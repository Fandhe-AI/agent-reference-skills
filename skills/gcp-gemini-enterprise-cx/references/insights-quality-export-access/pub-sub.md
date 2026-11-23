---
source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/pub-sub
---

# Pub/Sub Notifications

Enabling Pub/Sub notifications sends a notification each time a CX Insights event completes. You can configure notifications for all events or only specified events.

## Signature / Usage

### Prerequisite

Create a Pub/Sub topic and a pull subscription. Not in the official docs: the REST example below uses two topic IDs, `TOPIC_ID_1` and `TOPIC_ID_2`, so create a topic and a pull subscription for each topic ID that you use, or put the same topic ID in both places. The official docs do not say which principal publishes the notifications, so this page gives no publish grant (see Notes). The `create-conversation` and `update-conversation` message data is the Conversation itself, and `create-analysis` delivers an operation whose response is an analysis (see the table below), so before enabling any of them, including both topics that the examples set (`TOPIC_ID_1` for `create-conversation`, `TOPIC_ID_2` for `create-analysis`), check each topic's existing subscriptions and IAM and limit subscribers to approved recipients.

### Enable notifications for specific events (REST)

Requires the `contactcenterinsights.settings.update` permission. Not in the official docs: the Python example below also needs `contactcenterinsights.settings.get` (listed in the IAM roles and permissions reference), because it reads the current settings first. The sample configures notifications only when a conversation or an analysis is created. Examples use the global instance (resource location `us-central1`). Placeholders: `PROJECT_ID`, `TOPIC_ID_1` (conversation creation) and `TOPIC_ID_2` (analysis creation), a unique ID per notification topic. Request: `PATCH https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/settings?updateMask=pubsubNotificationSettings` (the source writes the mask in snake_case; see Notes) with body:

Not in the official docs: the official docs do not say whether an update with `updateMask=pubsubNotificationSettings` merges the map with the stored entries or replaces it, so the REST body is for a project with no notifications set yet; if others exist, get the current settings first and include every entry to keep. The Python example reads the current map and keeps other events, but replaces the existing destinations of its two events. Changes made between the read and the update are overwritten, so route all writers of these settings (people or automation) through one place that applies changes one at a time, each time reading and then updating.

Adapted (not in the official docs): removed the trailing comma after the closing brace so the body is valid JSON.

```json
{
  "pubsub_notification_settings": {
    "create-conversation": "projects/PROJECT_ID/topics/TOPIC_ID_1",
    "create-analysis": "projects/PROJECT_ID/topics/TOPIC_ID_2"
  }
}
```

Save the body in `pub-sub-request.json` and run:

Adapted (not in the official docs): the `updateMask` query value is written in lowerCamelCase, `pubsubNotificationSettings` (see Notes). The access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. Success needs curl exit 0 and a 2xx status (a 3xx exits 0 in curl); otherwise it prints the status and exits non-zero. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers. The command reads `pub-sub-request.json` instead of the source's `request.json`.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || { echo "no access token; nothing sent" >&2; exit 1; }
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X PATCH \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @pub-sub-request.json \
     "https://contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/settings?updateMask=pubsubNotificationSettings") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; printf '%s\n' "$R"
case "$rc:$S" in 0:2??) ;; *) echo "request failed (HTTP $S)" >&2; exit 1 ;; esac )
```

Response:

```json
{
  "name": "projects/PROJECT_ID/locations/us-central1/settings",
  "createTime": "2021-01-20T10:10:10.123000Z",
  "updateTime": "2021-01-20T11:11:11.456000Z",
  "pubsubNotificationSettings": {
    "create-conversation": "projects/PROJECT_ID/topics/TOPIC_ID_1",
    "create-analysis": "projects/PROJECT_ID/topics/TOPIC_ID_2"
  }
}
```

### Enable notifications (Python)

Not in the official docs: this client uses ADC. With `CLOUDSDK_CONFIG` set as it was for the setup login (before-you-begin.md in insights-ingest-analysis), run it as `GOOGLE_APPLICATION_CREDENTIALS="${CLOUDSDK_CONFIG:-$HOME/.config/gcloud}/application_default_credentials.json" python3 your_script.py`, so it uses the same file as the setup check; otherwise an existing `GOOGLE_APPLICATION_CREDENTIALS` wins and it can run as another principal. `your_script.py` must import or contain the function below and call it with real arguments.

Adapted (not in the official docs): the function first reads the current settings with `get_settings(name=...)` (`google-cloud-contact-center-insights` 1.29.0), copies their `pubsub_notification_settings` map and sets only the two keys, because the official docs do not say whether the update merges or replaces the map. Changes made between the read and the update are overwritten, so route all writers of these settings (people or automation) through one place that applies changes one at a time, each time reading and then updating. The update mask is `field_mask_pb2.FieldMask(paths=["pubsub_notification_settings"])`, the same field as the REST request's `updateMask=pubsubNotificationSettings` (a Python `FieldMask` takes the proto field name in snake_case), instead of the source's `protobuf_helpers.field_mask(None, type(settings).pb(settings))`, which builds the mask from every field set on `settings` (including `name`).

```python
from google.cloud import contact_center_insights_v1
from google.protobuf import field_mask_pb2


def enable_pubsub_notifications(
    project_id: str, topic_create_conversation: str, topic_create_analysis: str
) -> None:
    """Enables Cloud Pub/Sub notifications for specified events.

    Args:
        project_id:
            The project identifier. For example, 'my-project'.
        topic_create_conversation:
            The Cloud Pub/Sub topic to notify of conversation creation events.
            Format is 'projects/{project_id}/topics/{topic_id}'.
            For example, 'projects/my-project/topics/my-topic'.
        topic_create_analysis:
            The Cloud Pub/Sub topic to notify of analysis creation events.
            Format is 'projects/{project_id}/topics/{topic_id}'.
            For example, 'projects/my-project/topics/my-topic'.

    Returns:
        None.
    """
    insights_client = contact_center_insights_v1.ContactCenterInsightsClient()
    settings_name = (
        contact_center_insights_v1.ContactCenterInsightsClient.settings_path(
            project_id, "us-central1"
        )
    )

    # Keep the notification settings that already exist.
    current = insights_client.get_settings(name=settings_name)
    notifications = dict(current.pubsub_notification_settings)
    notifications["create-conversation"] = topic_create_conversation
    notifications["create-analysis"] = topic_create_analysis

    # Construct a settings resource.
    settings = contact_center_insights_v1.Settings()
    settings.name = settings_name
    settings.pubsub_notification_settings = notifications

    update_mask = field_mask_pb2.FieldMask(paths=["pubsub_notification_settings"])

    # Call the Insights client to enable Pub/Sub notifications.
    insights_client.update_settings(settings=settings, update_mask=update_mask)
    print("Enabled Pub/Sub notifications")
```

## Options / Props

### Content of the Pub/Sub message

| Trigger | Message Data | Message Attributes |
|---|---|---|
| create-analysis | [Long-running operation](https://docs.cloud.google.com/gemini-enterprise-cx/insights/reference/rpc/google.longrunning#google.longrunning.Operation) whose response is an [analysis](https://docs.cloud.google.com/gemini-enterprise-cx/insights/reference/rpc/google.cloud.contactcenterinsights.v1#google.cloud.contactcenterinsights.v1.Analysis) | `{"operation_name": "projects/{project}/locations/{location}/operations/{operation}"}` |
| create-conversation | [Conversation](https://docs.cloud.google.com/gemini-enterprise-cx/insights/reference/rpc/google.cloud.contactcenterinsights.v1#google.cloud.contactcenterinsights.v1.Conversation) | `{"conversation_name": "projects/{project}/locations/{location}/conversations/{conversation}"}` |
| export-insights-data | Long-running operation whose response is empty | `{"operation_name": "projects/{project}/locations/{location}/operations/{operation}"}` |
| ingest-conversations | Long-running operation whose response is empty | `{"operation_name": "projects/{project}/locations/{location}/operations/{operation}"}` |
| update-conversation | Conversation | `{"conversation_name": "projects/{project}/locations/{location}/conversations/{conversation}"}` |
| upload-conversation | Long-running operation whose response is empty | `{"operation_name": "projects/{project}/locations/{location}/operations/{operation}"}` |

## Notes

- Adapted from the official docs: the gcloud logging settings are our addition, not from the official docs. Measured only on gcloud 593.0.0: with `log_http=false`, `gcloud auth print-access-token` and its `application-default` form wrote the token to the gcloud log file; with `CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true`, no log file was written.
- Adapted from the official docs: `updateSettings` returns `Settings`, not a long-running operation (Discovery), so the example reports success only for curl exit 0 and a 2xx status; `--fail-with-body` does not fail on a 3xx. The body file is `pub-sub-request.json`, not the source's `request.json`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). The subshell with `set +x` keeps the token out of `set -x` / `bash -x` traces. `set +a` turns off allexport (GNU bash 5.3 manual, `set -a`: "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands."; zsh 5.9 `zshoptions`, `ALL_EXPORT (-a, ksh: -a)`: "All parameters subsequently defined are automatically exported."), and `unset TOKEN` (bash: "For each name, remove the corresponding variable or function.") drops a `TOKEN` inherited by the subshell together with its export attribute, so the token assigned next is not in curl's environment. `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. `-q` is placed first (`man curl` 8.7.1, `-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), because a `trace` / `trace-ascii` in `.curlrc` ("Enables a full trace dump of all incoming and outgoing data") would write the `Authorization` header to a file.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/pubsub (Pub/Sub Publisher; retrieved 2026-11-22 JST)
- Not in the official docs: the Insights Pub/Sub page names no publishing principal, so the page grants `roles/pubsub.publisher` ("Provides access to publish messages to a topic.") to no service agent; confirm the publisher before you grant publish on a topic, and grant it on that topic only.
- Corrected from the official docs: the source's REST command passes `?updateMask=pubsub_notification_settings`; in a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions." The page sends `updateMask=pubsubNotificationSettings`; the Python `FieldMask(paths=[...])` keeps the snake_case proto field name.
- Adapted from the official docs: the source's Python sample builds the update mask with `protobuf_helpers.field_mask(None, type(settings).pb(settings))`; `google.api_core.protobuf_helpers.field_mask` returns "the list of field names that have different values between the two messages", and `None` "will be interpreted as an empty message", so the mask covers every field set on `settings`. The page names only `pubsub_notification_settings`, as the REST request does, and its function first reads the current settings and keeps the other entries (see the Adapted line).
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/pub-sub (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1 (Discovery document `contactcenterinsights.v1`, revision 20261104)
- Adapted from the official docs: the original request body ends with `},` after the `pubsub_notification_settings` object, which is invalid JSON; the trailing comma was removed.
- The event names (for example `create-conversation`) are the keys of the `pubsubNotificationSettings` map (`contactcenterinsights.v1` Discovery document: a string-to-string map on `Settings`); the source's request body uses the snake_case field name and the response shows camelCase.
- The source also shows PowerShell, Java and Node.js forms.
- Not in the official docs: keeping other entries requires serializing all writers of the settings through one place.

## Related

- [export.md](./export.md)
- [regionalization.md](./regionalization.md)
