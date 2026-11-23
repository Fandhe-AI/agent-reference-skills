---
source: https://docs.cloud.google.com/contact-center/ccai-platform/docs/va-pass-data-parameters
---

# Pass Data Parameters to Virtual Agents

How to capture data parameters from inbound SIP headers and pass them to virtual agents, virtual task assistants, and outbound SIP headers; how to pass web SDK custom data to a virtual agent; and how to pass data mid-session with the Apps API.

## Signature / Usage

### Capture data parameters from inbound SIP headers

1. In the CCAI Platform portal, click **Settings > Operation Management**, and go to the **Data Parameters** pane.
2. Under **Voice**, select **Capture data parameters from inbound SIP headers in IVR sessions**.
3. To use SIP header data for caller ID, select **Use SIP header data for Caller ID** and enter the SIP header field name in **Field name**.
4. Only if storage is needed, after checking what is stored and who can read it, select **Include SIP header data in session CRM records** and/or **Include SIP header data in session metadata files**.
   Not in the official docs: that condition; the source describes this separately ("You can also configure CCAI Platform to include inbound SIP header data in CRM records and session metadata files."). Check which headers would be stored and where (the session CRM record or the session metadata file), and turn it on only if you can limit it to the headers you need; the official steps do not show a way to choose which headers are included. The official docs do not state whether **Use SIP header data for Caller ID** works with both settings off, so if caller ID is all you need, check that before you leave them off.
5. Click **Save Data Parameters**.

Not in the official docs: a SIP header value is whatever the party that set it sent, and the official docs do not say that CCAI Platform verifies it. Use a header for **Use SIP header data for Caller ID** only if a trusted carrier or session border controller (SBC) verifies and sets it, and removes or overwrites a header of that name that arrives from the caller. Do not treat a caller ID from a SIP header as proof of identity: for identity verification or authorization in the CRM or the virtual agent, use information that you verify separately.

CRM record (Salesforce, Zendesk, Kustomer and Custom CRM are supported):

```text
Call redirected to external SIP.
SIP destination: <<SIP Destination URI>>
Data parameters passed:
{
   "<<destination_field_#1>>" : "<<destination_value_#1>>",
   "<<destination_field_#2>>" : "<<destination_value_#2>>"
 }
```

Session metadata file:

```text
"sip_headers": {
  "header 1": "value 1",
  "header 2": "value 2"
}
```

### Pass data parameters to outbound SIP headers

"For pricing and implementation contact Support." The outbound SIP setup uses the automatic redirection capability: the parameters defined in the inbound SIP header are transmitted to the external destination assigned to the selected IVR queue.

1. Go to **Settings > Queue > IVR** and select the queue.
2. In the **Automatic Redirection** section, set the toggle to **Show**.
3. Click **Configure SIP Transfer**.
4. On the **Outbound SIP Configuration panel**, enter the **Destination SIP URI** in `+ccNumber@fqdn` format (256 character limit).
5. In the **Pass Data Parameters** section, set the toggle to **On** (it cannot be enabled until the **Destination SIP URI** has been entered).
   Not in the official docs: before you add parameters in the next step, confirm the destination and the purpose of the transfer, and add explicitly only the non-sensitive fields that the transfer needs; do not forward fields that carry credentials or customer identifiers.
6. Click **Add Parameter**. For a fixed parameter, select **Type** **Fixed** and enter **Destination Field** and **Destination Value**. For a dynamic parameter, select **Type** **Dynamic**, **Source** **SIP Header**, then **Incoming Field** (free text) and **Destination Field**. Click **Save**.
7. In **Data Records**, choose whether session metadata files or CRM records include the parameters. Click **Save**, then **Back to Settings**.

### Pass data parameters to virtual agents and virtual task assistants

Data parameters gather data from incoming calls, hold it during the call, and pass it back to Dialogflow CX services when the call is routed to a virtual agent or Virtual Task Assistant. Parameter types that can be added: Fixed parameters; CCAI Platform metadata parameters; SIP header parameters; Agent Form parameter (Virtual Task Assistant only).

- Fixed: **Type** **Fixed**, then **Destination Field** (the field name passed to Dialogflow CX) and **Destination Value**.
- CCAI Platform metadata: **Type** **Dynamic**, **Source** **CCAIP Metadata**, choose an **Incoming Field**, then **Destination Field**. Metadata types: **ANI (phone number)**, **Consumer ID**, **Call ID**, **Ticket ID (CRM)**, **Queue ID**, **DNIS/TFN**, **Latest agent ID**, **Latest agent email**, **Queue language**, **Current sentiment score**, **Overall Sentiment Score**.
- SIP header: **Type** **Dynamic**, **Source** **SIP Header**, **Incoming Field** (free text), **Destination Field**.
- Form (Virtual Task Assistant only): **Type** **Dynamic**, **Source** **Form**; enter the field name to display on the Agent Adapter; **Required** means it must be filled prior to transferring the session; enter the destination parameter (changes are accepted without being validated).
- Enable at the queue level: **Settings > Queue > IVR**, select the queue, confirm Virtual Agents are assigned, click **Edit Virtual Agent Assignments**, and set **Pass Data Parameters** to **On**.
- Click **Save** after a metadata or form parameter (the source shows none for the others), then complete **Data Records** as above.

### Pass data parameters from the web SDK to a virtual agent

Not in the official docs: this source names no web SDK version for this example. Web SDK v3 also calls `new UJET(...)`, but sets `customData` with `ccaas.config({...})`; for v3, follow `web-sdk-v3-getting-started.md` in the `ccai-platform-apis-sdks` category. Unsigned values are client-controlled: use them for display only, and base authentication, fraud or permission decisions on state verified on your server (see "Unsecured data" below).

Add unsigned custom data in the SDK:

```text
var ujet = new UJET({
[...]
  customData: {
  "k1": {
    "label": "Version",
    "value": "1.2.3"
  },
  "k2": {
    "label": "Dashboard",
    "value": "<http://example.com>"
  }
  }

})
```

Access it in the virtual agent with the following command, which outputs `1.2.3`:

```text
$session.params.valuek1
```

A data parameter command needs to be added for each key (a separate one for `k2`).

### Pass data parameters to virtual agents mid-session

A new Apps API endpoint receives data parameters from the SDK during chat sessions and passes them to a virtual agent if a corresponding session is ongoing (for example, authentication mid-session). Signed or unsigned data can be sent; the source says "all requests to the API are secured through an API key". Flow: custom data comes in through the SDK or Apps API endpoints; it is stored or merged with the existing data for the chat; it is attached to the `detect_response` call with the end-user's message; it is passed to the virtual agent; all new custom data is posted to the CRM. Not in the official docs: for `calls`, the flow names the chat for the merge and no channel for the CRM post; do not rely on either for a call. The SDK input goes to your authenticated server, and your server calls this Apps API endpoint with basic authentication as the Apps API page describes ("Requests use basic authentication."; apps-and-manager-apis.md in ccai-platform-apis-sdks: "The subdomain is used as the `{username}` variable." and "The token is used as the `{password}` variable."), applying the relay stop condition below; never embed the API token in browser or mobile code. The JWT signing on this page applies only to the custom data (the `signed_data` value), not to the Apps API request itself.

```text
POST
/apps/api/v1/[chats|calls]/:id/custom_data
```

Secured data (signed using JWT):

```json
{
"signed": true,
"signed_data": "JWT_SIGNED_DATA"
}
```

Second part of the same source block, shown directly after the request body. Not in the official docs: when signing, your server sets `iat` to the current Unix time and a short `exp` itself, never values taken from the client. For chats, the Apps API's Send custom data in chat example uses `JWT.encode(payload, 'Company secret', 'HS256')`. `'Company secret'` is a placeholder, not a literal; keep the real key on the server. That page names no configured secret: confirm it is the Company Secret in **Settings > Developer Settings** (Web SDK v3 authentication signs with it), not the API token that replaced it as the API password. For `calls` the docs state no key or algorithm; confirm in the portal or with support. The docs do not say how to set custom data time claims; only those come from the SDK end user authentication and web SDK v3 Express examples, which set them on the server when signing.

Adapted (not in the official docs): the source's fixed `exp` and `iat` values are replaced with the placeholders `"EXP_UNIX_SECONDS"` and `"IAT_UNIX_SECONDS"`, in quotes like the page's other placeholders so the JSON stays valid; your server replaces each quoted placeholder, quotes included, with a number when it signs (`iat` the current Unix time, `exp` a short lifetime after it).

```json
{
  "custom_data": {
    "reserved_verified_customer": {
      "value": true
    },
    "reserved_bad_actor": {
      "value": false
    },
    "reserved_repeat_customer": {
      "value": true
    },
    "field1": {
      "value": "dummy1"
    },
    "field2": {
      "value": "dummy2"
    }
  },
  "exp": "EXP_UNIX_SECONDS",
  "iat": "IAT_UNIX_SECONDS"
}
```

Unsecured data. Not in the official docs: unsigned data should carry only non-sensitive fields, such as display values: your server decides from its own authenticated session and records whether the end user is verified, a bad actor or a repeat customer, and sends the `reserved_verified_customer`, `reserved_bad_actor` and `reserved_repeat_customer` keys only in signed data. Do not base identity or fraud decisions on the merged data that the virtual agent receives, because signed and unsigned values are merged and the source does not say whether their origin can be told apart afterwards (see the next paragraph); make those decisions from the verified session state on your server side.

Signed and unsigned data both end up in the chat's custom data: the flow above says custom data "is stored or merged with the existing data for the chat". The official docs do not say whether a key sent unsigned can overwrite a key of the same name that arrived signed, or whether the signed origin of a value can still be told apart after the merge; the data parameter table lists **Signed parameters** and **Unsigned parameters** as separate dynamic types, but the Apps API section does not describe how the merged values keep that distinction. The following points are not stated in the official docs. If your server relays unsigned input from the client to the Apps API endpoint, check its keys against an allowlist of keys that are permitted unsigned, and reject (or strip) any other key, in particular every key you also send signed or use for verified attributes, such as `reserved_verified_customer`, `reserved_bad_actor` and `reserved_repeat_customer`. For both signed and unsigned data, the relay must derive the target call or chat ID in `/apps/api/v1/[chats|calls]/:id/custom_data` from the authenticated session on your server, or verify that the caller is allowed to update that ID, before it sends the request; never forward a client-supplied ID as is.

Adapted (not in the official docs): removed the `reserved_verified_customer`, `reserved_bad_actor` and `reserved_repeat_customer` entries from the unsigned example, because unsigned data is a claim from the caller and must not carry verification, fraud or customer-status flags; the `field1` and `field2` entries are as the source writes them.

```json
{
  "signed": false,
  "data": {
    "field1": {
      "value": "dummy1"
    },
    "field2": {
      "value": "dummy2"
    }
  }
}
```

## Options / Props

### Data parameters by channel

| Data parameter type |   | Customer Support Virtual Agent: Web | Customer Support Virtual Agent: Mobile | Customer Support Virtual Agent: IVR | Customer Support Virtual Agent: SMS | Task Virtual Assistant: Web | Task Virtual Assistant: Mobile | Task Virtual Assistant: IVR | Task Virtual Assistant: SMS |
|---|---|---|---|---|---|---|---|---|---|
| **Fixed** |   | ✔ | ✔ | ✔ |   |   |   | ✔ |   |
| **Dynamic** | **CContact Center AI Platform (CCAI Platform) metadata** | ✔ | ✔ | ✔ |   |   |   | ✔ |   |
| **Dynamic** | **Signed parameters** | ✔ | ✔ |   |   |   |   |   |   |
| **Dynamic** | **Unsigned parameters** | ✔ | ✔ |   |   |   |   |   |   |
| **Dynamic** | **SIP headers** |   |   | ✔ |   |   |   | ✔ |   |
| **Dynamic** | **Form** |   |   |   |   |   |   | ✔ |   |

## Notes

- The source writes the table with two header rows, which does not render as a Markdown table: `| Data parameter type || Customer Support Virtual Agent |||| Task Virtual Assistant ||||` followed by `| Data parameter type || Web | Mobile | IVR | SMS | Web | Mobile | IVR | SMS |`. Here the two rows are joined into one header row (columns 3 to 6 belong to Customer Support Virtual Agent and columns 7 to 10 to Task Virtual Assistant); every data row and cell is unchanged, including the source's spelling `CContact Center AI Platform`. The source warns the table might have inconsistencies as features are added; refer to your CCAI Platform portal for the available parameters.
- Data parameters that contain metadata can only be passed to virtual agents, not to outbound SIP headers.
- The web SDK block is tagged `text` because it contains a `[...]` elision.
- Adapted from the official docs: the source's signed claims example ends with `"exp": 1734567890,` and `"iat": 1734560000`, fixed example values from late 2024, so a payload signed with them is already expired; the page uses the placeholders `"EXP_UNIX_SECONDS"` and `"IAT_UNIX_SECONDS"` instead.
- Corrected from the official docs: the source's unsigned example (`"signed": false`) starts its `data` object with `"reserved_verified_customer": { "value": true },`, `"reserved_bad_actor": { "value": false },` and `"reserved_repeat_customer": { "value": true },`, the same reserved keys as the signed example. Unsigned data is sent with only the Apps API key, and the custom data is merged with the chat's existing data and passed to the virtual agent, so unsigned values for these keys would be claims from the caller under the same keys as server-signed states. The page removes the three entries and keeps `field1` and `field2`; the source does not say which keys must be signed.
- Source: https://docs.cloud.google.com/contact-center/ccai-platform/docs/apps-api (Basic authentication; retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/contact-center/ccai-platform/docs/chat-platform-api-endpoints (Send custom data in chat; retrieved 2026-11-21)
- Source: https://docs.cloud.google.com/contact-center/ccai-platform/docs/sdk-end-user-auth (retrieved 2026-11-21)
- Source: https://docs.cloud.google.com/contact-center/ccai-platform/docs/web-sdk-v3-authenticate (retrieved 2026-11-21)
- Source: https://docs.cloud.google.com/contact-center/ccai-platform/docs/developer-settings (retrieved 2026-11-21)
- Source: https://docs.cloud.google.com/contact-center/ccai-platform/docs/va-pass-data-parameters (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [assign-virtual-agents-to-queues.md](./assign-virtual-agents-to-queues.md)
- [va-custom-payload.md](./va-custom-payload.md)
