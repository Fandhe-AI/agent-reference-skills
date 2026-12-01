---
source: https://docs.cloud.google.com/sap/docs/architectures/abap-sdk/interactive-google-chat-apps-for-sap
---

# Interact with SAP workflows from Google Chat (interactive Chat apps)

Reference architecture for interactive Google Chat apps for SAP, built with the on-premises or any cloud edition of ABAP SDK for Google Cloud. In addition to receiving notifications, users act on SAP workflows (approve or reject requests, ask for more details) from Google Workspace. An Apps Script project handles the card button clicks and publishes the actions to a Pub/Sub topic, which SAP pulls with the ABAP SDK. Audience: ABAP developers, SAP solution architects and cloud architects familiar with Google Chat apps.

## Signature / Usage

### Components

| # | Component | Details |
| --- | --- | --- |
| 1 | SAP processes or transactions | Any SAP process or transaction that sends messages to users |
| 2 | ABAP SDK for Google Cloud | Bridge between SAP and Google Cloud, with secure HTTPS communication to the Google Chat API |
| 3 | Google Chat app project | The Google Cloud project where the Google Chat API is enabled and the Chat app is configured |
| 4 | Chat space | A dedicated room in Google Chat where the Chat app resides |
| 5 | Apps Script project | Where the Chat app logic that receives and processes messages is implemented |
| 6 | Pub/Sub | The Apps Script project publishes user actions such as approvals or rejections to a Pub/Sub topic; the ABAP SDK uses a Pub/Sub subscription to pull these messages so SAP can process the actions and update business processes |

Use case: purchase order (PO) and sales order (SO) approval workflows, where a user approves the order, rejects it or requests more details from the Chat app. System alerts and job status updates work as in the one-way pattern.

### Before you begin

- A Business or Enterprise Google Workspace account with access to Google Chat.
- A Google Cloud project with billing enabled; each Chat app requires its own Google Cloud project (one Chat app per project).
- The on-premises or any cloud edition of ABAP SDK for Google Cloud is installed and configured, and the Google Chat API is enabled in the project.

### Set up an Apps Script project

Implement the Chat app logic in an Apps Script project written in JavaScript: create a script, link your Google Cloud project to it, create a deployment and note the deployment ID. Then in the Google Chat API **Configuration**: **App name** `Quickstart SAP App`, **Avatar URL** `https://developers.google.com/chat/images/quickstart-app-avatar.png`, **Description** `Quickstart app for SAP`, **Connection settings** **Apps Script** with the deployment ID, and save. Add the Chat app to a Chat space.

The following script handles the `OnCardClicked` event: it reads the clicked button and the intended action, finds the matching function in the Chat app and runs it, and logs an error if no function matches.

```javascript
function onCardClick(event) {
console.info(event);
let message = 'Button Clicked';
// Get the function name from parameter
var functionToCall = event.action.parameters[0].value;
// Get the action name from parameter
var actionTaken = event.action.parameters[1].value;
// Call the function dynamically
if (this[functionToCall]) {
  this[functionToCall](actionTaken);
} else {
  // Handle invalid function name
  console.log('Function not found:', functionToCall);
}
return { "text": message };
}
```

### Authentication

Same as the one-way Chat app: authentication as a Chat app with access tokens, using a service account and a client key with scope `https://www.googleapis.com/auth/chat.bot` (see the client key table on the one-way page). Authentication as a Chat user uses OAuth 2.0 client credentials.

### Send an interactive card

Design cards with the custom interface `ZGOOG_IF_CHAT_CARDS_V2` from the GitHub repository (`GoogleCloudPlatform/google-cloud-abap`, `abap-sdk/ZGOOG_SDK_RECIPES/ZGOOG_SDK_CHAT_RECIPE`) and send them with the `CREATE_MESSAGES` method of `/GOOG/CL_CHAT_V1`. The sample card carries the purchase order number, document date, document type, supplier, shipping type, a link that opens the purchase order display in an SAP Fiori app and an approve button. The excerpt below builds the buttons: **Display Purchase Order** opens a link (replace the URL with the Fiori application URL), and **Approve Purchase Order** and **Reject Purchase Order** call the Apps Script function `onCardClick` with the parameters `functionToCall` (`sendToPubSub`, the function name in Apps Script) and `action` (`approved` or `rejected`).

Warning: the Apps Script excerpt above only dispatches to `this[functionToCall]`, and the source does not define a `sendToPubSub` function anywhere. Until you write that function (it publishes the user action to the Pub/Sub topic, per the components table), clicking the approve or reject button only logs `Function not found: sendToPubSub`. The source also does not give the SAP-side code that pulls the messages from the Pub/Sub subscription.

```abap
ls_button = VALUE #( text  = 'Display Purchase Order'
                     color = VALUE zgoog_if_chat_cards_v2=>ty_color( alpha = '1'
                                                                     blue  = '1'
                                                                     green = '0'
                                                                     red   = '1' ) ).

" Replace this with URL for Fiori Application
ls_button-on_click-open_link-url = 'https://developers.google.com/workspace/chat'.
ls_widget-button_list-buttons = VALUE #(  BASE ls_widget-button_list-buttons
                                         ( ls_button ) ).
CLEAR ls_button.

ls_button = VALUE #( text                     = 'Approve Purchase Order'
                     on_click-action-function = 'onCardClick'
                     color                    = VALUE zgoog_if_chat_cards_v2=>ty_color( alpha = '1'
                                                                                        blue  = '0.2'
                                                                                        green = '0.4'
                                                                                        red   = '0' ) ).
ls_param-key   = 'functionToCall'.
ls_param-value = 'sendToPubSub'.  " Replace this with function name on AppsScript
ls_button-on_click-action-parameters = VALUE #( BASE ls_button-on_click-action-parameters
                                                ( ls_param ) ).
CLEAR ls_param.

ls_param-key   = 'action'.
ls_param-value = 'approved'.    " Indicate approval action has taken place
ls_button-on_click-action-parameters = VALUE #( BASE ls_button-on_click-action-parameters
                                                ( ls_param ) ).
CLEAR ls_param.

ls_widget-button_list-buttons = VALUE #(  BASE ls_widget-button_list-buttons
                                         ( ls_button ) ).
CLEAR ls_button.

ls_button = VALUE #( text                     = 'Reject Purchase Order'
                     on_click-action-function = 'onCardClick'
                     color                    = VALUE zgoog_if_chat_cards_v2=>ty_color( alpha = '1'
                                                                                        blue  = '0'
                                                                                        green = '0'
                                                                                        red   = '0.7' ) ).

ls_param-key   = 'functionToCall'.
ls_param-value = 'sendToPubSub'.  " Function name on AppsScript
ls_button-on_click-action-parameters = VALUE #( BASE ls_button-on_click-action-parameters
                                                ( ls_param ) ).
CLEAR ls_param.

ls_param-key   = 'action'.
ls_param-value = 'rejected'.    " Indicate reject action has taken place
ls_button-on_click-action-parameters = VALUE #( BASE ls_button-on_click-action-parameters
                                                ( ls_param ) ).
CLEAR ls_param.

ls_widget-button_list-buttons = VALUE #(  BASE ls_widget-button_list-buttons
                                         ( ls_button ) ).
CLEAR ls_button.

ls_section-widgets = VALUE #( BASE ls_section-widgets
                              ( ls_widget ) ).

ls_card_v2-sections = VALUE #( ( ls_section ) ).

ls_card-card = REF #( ls_card_v2 ).
ls_input-cards_v2 = VALUE #( (  ls_card ) ).
```

The full program (`zsend_interactive_card`) then calls `lo_chat->create_messages( ... )` with `iv_p_spaces_id`, `is_input` and the returned `es_output`, `ev_ret_code`, `ev_err_text` and `es_err_resp`, and checks `lo_chat->is_error( lv_ret_code )`. Replace `CLIENT_KEY` and `SPACE_ID` (the ID in the space URL). The full program is on GitHub at `GoogleCloudPlatform/google-cloud-abap`, `abap-sdk/ZGOOG_SDK_RECIPES/ZGOOG_SDK_CHAT_RECIPE/zsend_interactive_card.prog.abap`.

## Options / Props

### Design alternative for S/4HANA or ECC hosted on Google Cloud

| Step | What happens |
| --- | --- |
| 1 | The originating SAP process or transaction sends messages to users |
| 2 | The ABAP SDK sends messages by calling the Google Chat API method `spaces.messages.create` |
| 3 | The Google Chat API delivers the messages to the Chat space |
| 4 | Space users receive the notification and respond, for example by clicking a button |
| 5 | The user action invokes the Apps Script project |
| 6 | The Apps Script project invokes the Pub/Sub API to publish the messages |
| 7 | A Cloud Run function processes the messages and publishes events with an Eventarc trigger |
| 8 | The Cloud Run function calls the SICF node through a serverless VPC connector |
| 9 | The SAP system processes the event and triggers downstream actions |

This alternative needs logic in three layers: the ABAP layer (create the chat message, handle the event, run the business processes), the Apps Script layer (handle the event in the space, publish to a Pub/Sub topic) and Cloud Run functions (receive messages from the Pub/Sub subscription, optionally format them and call the SICF service on SAP through the VPC connector).

### Connection setting options

| Option | Detail |
| --- | --- |
| Apps Script (this architecture) | Backend code written in JavaScript in an Apps Script project |
| Cloud Run functions or App Engine with an HTTP endpoint | Build the Chat app logic with the Cloud libraries in languages such as Node.js, Java or Python; in the Chat app configuration under **Connection settings** select **HTTP endpoint URL** and give the URL of the Cloud Run function trigger |

Design considerations (Chat app name, time zones, controls on sensitive information and on adding users, the DLP API, Chat API quotas such as the `429: Too many requests` response, and Google Workspace pricing) match the one-way page.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/architectures/abap-sdk/interactive-google-chat-apps-for-sap (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Edition: the page targets the on-premises or any cloud edition of ABAP SDK for Google Cloud.
- The JavaScript sample is a fenced block inside a numbered step in the source and is dedented by 3 spaces. The ABAP sample is an indented code block (not fenced) of about 140 lines; only the contiguous excerpt that builds the buttons is shown, with the 4-space indent removed. The header, section and `create_messages` parts of the program are summarized above (the same structure as the card in the one-way page); the source also shows the Console steps and diagrams, which are omitted.
- The `Approve Purchase Order` and `Reject Purchase Order` buttons call `sendToPubSub` from the Apps Script project, which the source does not show; the Apps Script function `sendToPubSub` and the Pub/Sub pull on the SAP side are not given as code in the source. The sample URL `https://developers.google.com/workspace/chat` in the display button is a placeholder for the Fiori application URL.
- Boundaries: Apps Script, Google Chat and Google Workspace are covered by the gws skill; Pub/Sub by gcp-messaging-workflows; Cloud Run functions by gcp-run; Eventarc by gcp-messaging-workflows; the serverless VPC connector by gcp-networking; the DLP API by gcp-sdp-fraud-defense.
- The `/GOOG/CL_CHAT_V1` class reference is not collected: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/reference/googcl_chat_v1.

## Related

- [google-chat-apps-for-sap.md](./google-chat-apps-for-sap.md)
- [data-protection-with-cloud-dlp.md](./data-protection-with-cloud-dlp.md)
