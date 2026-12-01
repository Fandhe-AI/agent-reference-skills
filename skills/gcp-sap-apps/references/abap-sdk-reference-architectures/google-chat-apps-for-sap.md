---
source: https://docs.cloud.google.com/sap/docs/architectures/abap-sdk/google-chat-apps-for-sap
---

# Send SAP notifications to Google Chat (one-way Chat apps)

Reference architecture for one-way Google Chat apps for SAP: an SAP process sends messages to a Chat space through the Google Chat API with the on-premises or any cloud edition of ABAP SDK for Google Cloud (`CREATE_MESSAGES` of `/GOOG/CL_CHAT_V1`). Users receive notifications such as alarm reporting, workflow alerts, system alerts and job completion updates in Google Workspace but cannot respond to the Chat app. Audience: ABAP developers, SAP solution architects and cloud architects familiar with Google Chat apps.

## Signature / Usage

### Components

| # | Component | Details |
| --- | --- | --- |
| 1 | SAP processes or transactions | Any SAP process or transaction that sends user notifications; the trigger for communication through Google Chat |
| 2 | ABAP SDK for Google Cloud | Bridge between SAP and Google Cloud, with secure HTTPS communication to the Google Chat API |
| 3 | Google Chat app project | The Google Cloud project where the Google Chat API is enabled and the Chat app is configured |
| 4 | Chat space | A dedicated room in Google Chat where the Chat app resides and gives a real-time stream of information from SAP |

Use cases: workflow event notification (for example a purchase order approved or rejected), system alerts to a space for system admins (disk space usage, long-running operations, cache locks, license expiry), and job status updates for long-running custom jobs.

### Before you begin

- A Business or Enterprise Google Workspace account with access to Google Chat.
- A Google Cloud project with billing enabled; each Chat app requires its own Google Cloud project, so you can configure only a single Chat app in one project.
- The on-premises or any cloud edition of ABAP SDK for Google Cloud is installed and configured, and the Google Chat API (`chat.googleapis.com`) is enabled in the project.

### Configure the Google Chat app

In the Google Cloud console, open the Google Chat API, click **Manage**, then **Configuration**: set **App name** to `Quickstart SAP App`, **Avatar URL** to `https://developers.google.com/chat/images/quickstart-app-avatar.png`, **Description** to `Quickstart app for SAP`, disable interactive features and save. Then add the Chat app to a Chat space from Google Chat or Gmail.

### Set up authentication

A Chat app can authenticate as the app itself (a service account, for automated tasks such as system notifications) or as a user (to act on behalf of a user). The ABAP SDK supports both: access tokens or JSON Web Tokens for the Chat app, and OAuth 2.0 client credentials for a Chat user. This architecture authenticates as a Chat app with access tokens: configure the OAuth consent screen and scopes, create a service account (optionally assign roles), and configure a client key in the SAP system.

### Send a text message

Messages are JSON-based; Chat apps can send text messages (plain text) and card messages (format, content and behavior of cards displayed in a space). Replace `CLIENT_KEY` (the client key configured for authentication), `TEXT_MESSAGE` and `SPACE_ID` (the ID of the Chat space, found in the URL when the space is open in a web browser).

Adapted (not in the official docs): the source continues to `create_messages` after the constructor raised `/goog/cx_sdk`, which calls a method on an unbound reference; the program returns in that `CATCH` block.

```abap
REPORT zsend_text_message.

DATA lv_client_key TYPE /goog/keyname.
DATA ls_input      TYPE /goog/cl_chat_v1=>ty_072.
DATA lv_space_id   TYPE string.

lv_client_key = 'CLIENT_KEY'.
ls_input-text = 'TEXT_MESSAGE'.
lv_space_id   = 'SPACE_ID'.

TRY.
    DATA(lo_chat) = NEW /goog/cl_chat_v1( iv_key_name = lv_client_key ).
  CATCH /goog/cx_sdk INTO DATA(lo_excp).
    " Handle exception here
    RETURN.
ENDTRY.

TRY.
    lo_chat->create_messages( EXPORTING iv_p_spaces_id = lv_space_id
                                        is_input       = ls_input
                              IMPORTING ev_ret_code    = DATA(return_code)
                                        ev_err_text    = DATA(error_text)
                                        es_err_resp    = DATA(err_resp) ).
  CATCH /goog/cx_sdk INTO lo_excp.
    " Handle exception here
ENDTRY.

IF /goog/cl_chat_v1=>is_success( iv_code = return_code ) = abap_true.
  " Handle success here
ELSE.
  " Handle error here
ENDIF.
```

### Send a card message

Cards present titles, images, buttons and more; the source's example is a purchase order workflow card (purchase order number, document date, document type, supplier, shipping type). For card development use the custom interface `ZGOOG_IF_CHAT_CARDS_V2` (ABAP types for cards) from the GitHub repository `GoogleCloudPlatform/google-cloud-abap`, `abap-sdk/ZGOOG_SDK_RECIPES/ZGOOG_SDK_CHAT_RECIPE`; the card is built in `ls_card_v2` and assigned with `ls_input-cards_v2` before the same `create_messages` call.

## Options / Props

### Client key for Google Chat (SAP system)

| Field | Value |
| --- | --- |
| Google Cloud Key Name | Name of the client key configuration, for example `ABAP_SDK_CHAT` |
| Google Cloud Service Account Name | The service account that has access to the Google Chat API, for example `sap-example-svc-acct@example-project-123456.iam.gserviceaccount.com` |
| Google Cloud Scope | `https://www.googleapis.com/auth/chat.bot` |
| Google Cloud Project Identifier | ID of the project that contains the enabled Google Chat API |
| Command name | Leave blank |
| Authorization Class | `/GOOG/CL_AUTH_GOOGLE` for access tokens; `/GOOG/CL_AUTH_JWT` for JWT |
| Token Caching | Whether retrieved access tokens are cached; the source recommends enabling it after you finish configuring and testing the connection |
| Token Refresh Seconds | Seconds before an access token expires and must be refreshed; default `3500` |
| Authorization Parameter 1 / 2 | Leave blank |

### Design considerations

| Area | Guidance |
| --- | --- |
| Chat app name | A clear, meaningful name that reflects the app's functions or integrated services |
| Time zones | A space can have members in many time zones: transmit messages at a convenient time, or designate members to spaces with a shared time zone and add logic to choose the space |
| Security, privacy, compliance | Control sharing of sensitive information (customer contact details, IBAN, need-to-know data) in spaces, set rules for adding users to spaces where the app is added, consider the DLP API to desensitize message contents, and have Google Workspace admins follow Google's recommended best practices |
| Quotas and limits | The Google Chat API is a shared service; exceeding a quota returns `429: Too many requests` |
| Cost | The Chat API has no usage fees, but Google Chat is a Google Workspace product with bundled pricing (individual components cannot be purchased) |

## Notes

- Adapted from the official docs: the text message sample returns when creating `/goog/cl_chat_v1` raises `/goog/cx_sdk`, instead of calling `create_messages` on the unbound `lo_chat`.
- Source: https://docs.cloud.google.com/sap/docs/architectures/abap-sdk/google-chat-apps-for-sap (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Edition: the page targets the on-premises or any cloud edition of ABAP SDK for Google Cloud. Design alternative from the source: the SAP BTP edition gives similar results by adapting the resources.
- The text message sample is an indented code block in the source (not fenced); it is fenced here with the 4-space indent removed. The source's card message sample (about 95 lines building a `ZGOOG_IF_CHAT_CARDS_V2` card with `decorated_text` widgets) is omitted; the interactive page shows the card code with action buttons. The source also shows the Console steps for the Chat app and authentication, a space ID screenshot and diagrams, which are omitted.
- The scope `https://www.googleapis.com/auth/chat.bot` and the service account are the source's example values. Keep message contents free of data your space members should not see (see the design considerations).
- Boundaries: Google Chat, Google Workspace and the Chat API are covered by the gws skill; the DLP API by gcp-sdp-fraud-defense; service accounts and IAM by gcp-foundation. Authentication in the ABAP SDK is covered by the abap-sdk-authentication category of this skill (https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-access-token and https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-jwt; OAuth 2.0 client credentials: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-oauth-client-credentials).
- The `/GOOG/CL_CHAT_V1` class reference is not collected: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/reference/googcl_chat_v1.

## Related

- [interactive-google-chat-apps-for-sap.md](./interactive-google-chat-apps-for-sap.md)
- [data-protection-with-cloud-dlp.md](./data-protection-with-cloud-dlp.md)
