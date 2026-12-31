# samples

| Name | Description | Path |
| --- | --- | --- |
| Minimal app manifest | A JSON manifest for a bot with one slash command, event subscriptions and interactivity. | [app-manifest.md](./app-manifest.md) |
| OAuth v2 installation | A Flask app that sends the user to the authorize page with a `state` value, then exchanges the code with `oauth.v2.access` and stores the tokens. | [oauth-installation.md](./oauth-installation.md) |
| Request signature verification | Reject requests that are not signed by Slack, using the verifiers of the Python SDK and Bolt for JavaScript. | [request-signature-verification.md](./request-signature-verification.md) |
| Modal with input validation | Open a modal from a slash command, and reject invalid input on `view_submission`. | [modal-input-validation.md](./modal-input-validation.md) |
| Approval request message | Post an approve / deny message with Block Kit, handle the click and replace the message through `response_url`. | [approval-message.md](./approval-message.md) |
| Publishing the App Home tab | Publish a Home tab view for the user who opens the app, with `views.publish`. | [app-home-publish.md](./app-home-publish.md) |
| Agent response streaming and session status | Answer a mention with a streamed reply and set the session status from `processing` to `active`. | [agent-response-streaming.md](./agent-response-streaming.md) |
