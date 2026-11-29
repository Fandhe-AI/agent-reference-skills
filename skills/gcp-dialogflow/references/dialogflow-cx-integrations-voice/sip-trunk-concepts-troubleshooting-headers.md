---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/integration/sip-trunk/concepts-troubleshooting
---

# SIP Trunk: SIP Headers and Call Control

SIP headers for the SBC to Google Telephony Platform (GTP) SIP trunk: the conversation ID in `Call-Info` or `UUI`, session parameters from `UUI` and `x-` headers, human-agent media labels, participant roles and media stream order, and passing data out on `SIP REFER` (transfer), `SIP INVITE` (conference) and `SIP BYE`.

## Signature / Usage

### `Call-Info` SIP header

The conversation profile was created with `sipConfig.createConversationOnTheFly` set to `true`, so the SBC must generate the conversation ID dynamically in the SIP INVITE using the `Call-Info` or `UUI` header. The conversation ID must match `[a-zA-Z][a-zA-Z0-9_-]*` with a length of 3 to 64 characters; a common pattern prefixes the INVITE `Call-ID` (for example `297363723_79131759_799783510`) with `"CID-"`.

```text
Call-Info: <http://dialogflow.googleapis.com/v2beta1/projects/$PROJECT_ID/conversations/$CONVERSATION_ID>;purpose=Goog-ContactCenter-Conversation
```

```text
Call-Info: <http://dialogflow.googleapis.com/v2beta1/projects/gcp-project-id-12345/conversations/CID-297363723_79131759_799783510>;purpose=Goog-ContactCenter-Conversation
```

### `UUI` SIP header

If `Call-Info` is not supported, pass the same URL hex-encoded with `purpose=Goog-ContactCenter-Conversation`:

```text
User-to-User: 687474703a2f2f6469616c6f67666c6f772e676f6f676c65617069732e636f6d2f763262657461312f70726f6a656374732f6763702d70726f6a6563742d69642d31323334352f636f6e766572736174696f6e732f4349442d3239373336333732335f37393133313735395f373939373833353130;encoding=hex;purpose=Goog-ContactCenter-Conversation
```

To pass data into the agent as a session parameter, send hex-encoded key-value pairs with `purpose=Goog-Session-Param`; this creates the session parameter `uui-headers` (a list of decoded payload strings). Example for `key1=value1;key2=value2`:

```text
User-to-User: 6B6579313D76616C7565313B6B6579323D76616C756532;encoding=hex;purpose=Goog-Session-Param
```

```json
{
    "uui-headers": ["key1=value1;key2=value2"]
}
```

Read the value of `key2` from the first `UUI` header (index `0` of the `uui-headers` list) in a flow, or in a Playbook code block:

Adapted (not in the official docs): `$session.params.uui-headers` is wrapped in `$sys.func.GET(..., 0)` so that `SPLIT` receives the first header string instead of the list.

```text
$sys.func.GET($sys.func.SPLIT($sys.func.GET($sys.func.SPLIT($sys.func.GET($session.params.uui-headers,0),";"),1),"="),1)
```

```python
def _get_fromuui(attribute):
    try:
        uui_headers_src = history.playbook_input.action_parameters['uui-headers']
        # If uui_headers_src is a string, split by ';'
        if isinstance(uui_headers_src, str):
            headers = uui_headers_src.split(';')
        else:
            # If it's a list, join and split
            headers = ';'.join(uui_headers_src).split(';')
        for header in headers:
            header = header.strip()
            if header.lower().startswith(f"{attribute.lower()}="):
                return header[len(attribute) + 1:]
        return ""
    except Exception:
        return ""
```

### SIP x-headers

SIP headers starting with `x-` are available in the `x-headers` session parameter with the `x-` prefix removed. For `x-billing-id: 12345`:

```json
{
    "x-headers": {
        "billing-id": "12345"
    }
}
```

```text
$session.params.x-headers.billing-id
```

### Human-agent media label and participant roles

Set the SDP media label attribute of the human-agent RTP stream to pass human-agent information:

```text
a=label:7382373482
```

By default the first media stream is the `END_USER` role and subsequent streams are `HUMAN_AGENT`. To change this (for example outbound calling), append `roles` to the URL in the header (`Call-Info` or `UUI`):

```text
http://dialogflow.googleapis.com/v2beta1/projects/gcp-project-id-12345/conversations/CID-297363723_79131759_799783510?roles=HUMAN_AGENT,END_USER
```

### Transfer, conference, and pass data out in BYE

Use `SIP REFER` to transfer to a SIP endpoint: put a payload in the `Live agent handoff` field and set `Telephony transfer call` to the number in the outbound `Refer-To` field.

```json
{
    "sip-refer": true,
    "uui-headers": [
        "key1=value1;key2=value2"
    ],
    "x-headers": {
        "header1": "value1",
        "header2": "value2"
    }
}
```

For `SIP INVITE` (conference, keeps Google in the media path for Agent Assist) and for data passed out in a `SIP BYE` (navigating to `End Session`), use the same payload without `sip-refer`:

```json
{
    "uui-headers": [
        "key1=value1;key2=value2"
    ],
    "x-headers": {
        "header1": "value1",
        "header2": "value2"
    }
}
```

Resulting headers:

```text
User-to-User: <hex encoded "key1=value1;key2=value2">;encoding=hex;purpose=Goog-Session-Param
x-header1: value1
x-header2: value2
```

## Notes

- The Google Cloud project ID in the header is the project used in [sip-trunk-cloud-setup.md](./sip-trunk-cloud-setup.md).
- Do not pass PII user data in SIP headers for compliance reasons; use them only to pass non-PII key-value pairs.
- Corrected from the official docs: the source's snippet "splits it multiple times to access the appropriate value for the `key2` variable in the string" with `$sys.func.GET($sys.func.SPLIT($sys.func.GET($sys.func.SPLIT($session.params.uui-headers,";"),1),"="),1)`, passing the whole `uui-headers` list to `SPLIT`. The system functions reference describes `SPLIT`'s first argument as "the string to split" and says to use `TO_TEXT` "to convert values of other types (such as number, object, list) to a string", and `GET` takes "the index (0-indexed) of the desired value" (https://docs.cloud.google.com/dialogflow/cx/docs/reference/system-functions, retrieved 2026-11-28). The expression above first takes the header string at index `0` (`key1=value1;key2=value2` in the example payload), splits it on `;` and takes index `1` (`key2=value2`), then splits on `=` and takes index `1` (`value2`). With multiple UUI headers, change the first index to read another header.
- If your SBC supports sending multiple UUI headers, you can send individual key-value strings per UUI header to make them available as individual values in the `uui-headers` session parameter.
- The Python function is called from a trigger in the Playbook's code blocks (the source names `@PlaybookStartHandler`, called on entering the Playbook); other functions call it to get values from the `uui-headers` parameter.
- Data sent in additional `UUI` headers with other `purpose` values is added to `Conversation.telephonyConnectionInfo` and is not available to the Dialogflow CX agent at runtime.
- The human-agent media label is populated in the `sip_recording_media_label` field and is available in the `New message notification` pubsub topic containing the transcripts (`Message.attributes`). Pub/Sub itself is covered by gcp-messaging-workflows.
- `SIP REFER` alone uses the payload `{"sip-refer": true}`; the payload above adds two key-value pairs in a UUI header and two x-headers.
- The `Call-Info` URL is written with `http://` exactly as in the source.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/integration/sip-trunk/concepts-troubleshooting (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [sip-trunk-concepts-troubleshooting.md](./sip-trunk-concepts-troubleshooting.md)
- [sip-trunk-cloud-setup.md](./sip-trunk-cloud-setup.md)
- [sip-trunk-overview.md](./sip-trunk-overview.md)
