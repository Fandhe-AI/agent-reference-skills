---
source: https://docs.slack.dev/authentication/binding-accounts-across-services
---

# Binding accounts across services

Link a Slack user to a user in your own system with a one-time association URL, typically triggered by a slash command.

## Signature / Usage

1. The app gets the slash command POST with the Slack user ID; if the user is already known, act on their behalf.
2. Otherwise generate a nonce, store it with the Slack user ID, and send a URL containing it to a login-protected page as an ephemeral message.
3. After login, the internal system reads the nonce and stores its user ID together with the Slack user ID.
4. Show success and confirm in a DM with `chat.postMessage`.

```mermaid
sequenceDiagram
    participant User
    participant App
    participant Slack
    participant System as Internal system
    User->>Slack: Invokes slash command
    Slack->>App: Sends payload to slash command endpoint
    App->>App: Looks up Slack user in datastore
    App->>App: Generates nonce and saves it alongside user ID
    App->>Slack: Sends association URL (response_url)
    Slack->>User: Sends association URL as ephemeral message
    User->>System: Clicks association URL
    System->>App: Sends nonce and system user ID
```

## Notes

- Internal systems need a new endpoint for the binding.
- Ephemeral messages are visible only to the invoking user.
- To post in a restricted channel, the app must be installed by a team admin approver or a user with posting permission there.
- Options: which actions trigger binding, DM instead of ephemeral message, URL expiry, and a personal API token for the internal app after binding.
- Sample app: `https://github.com/slackapi/template-account-binding`.

## Related

- [Verifying requests](./verifying-requests.md)
- [Slash commands](https://docs.slack.dev/interactivity/implementing-slash-commands)
