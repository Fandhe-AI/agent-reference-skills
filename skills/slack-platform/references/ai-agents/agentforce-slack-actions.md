---
source: https://docs.slack.dev/ai/customizing-agentforce-agents-with-custom-slack-actions
---

# Agentforce custom Slack actions

Let an Agentforce agent call the Slack Web API through Apex invocable actions authenticated with a Named Credential.

## Signature / Usage

Slack app manifest:

```yaml
display_information:
  name: Agentforce Custom Actions
features:
  bot_user:
    display_name: Agentforce Custom Actions
    always_online: false
oauth_config:
  scopes:
    bot:
      - chat:write
      - chat:write.public
      - mpim:read
      - reactions:write
      - channels:history
      - canvases:write
      - channels:join
      - channels:read
      - team:read
settings:
  org_deploy_enabled: true
  socket_mode_enabled: false
  token_rotation_enabled: false
```

Input class of the send-message action (excerpt):

```java
public class MessageInput {        
    @InvocableVariable(required=true description='ID of the channel to send to')
    public String channel_id;

    @InvocableVariable(required=true description='ID of the workspace to send to')
    public String workspace_id;
    
    @InvocableVariable(required=true description='Message text to send')
    public String text;
}
```

The invocable method (excerpt; the enclosing class and the `MessageOutput` class are on the source page):

```java
@InvocableMethod(label='Send Slack Message To Channel')
public static List<MessageOutput> sendMessage(List<MessageInput> inputs) {
    List<MessageOutput> outputs = new List<MessageOutput>();

    // Process each input (usually just one)
    for(MessageInput input : inputs) {
        MessageOutput output = new MessageOutput();
        output.is_success = false; // Default to false until success confirmed

        try {
            // Setup HTTP request to Slack API
            Http http = new Http();
            HttpRequest request = new HttpRequest();
            request.setEndpoint('callout:Slack_API/chat.postMessage');
            request.setMethod('POST');
            request.setHeader('Content-Type', 'application/json');

            // Construct message payload
            Map<String, String> body = new Map<String, String>{
                'channel' => input.channel_id,
                'text' => input.text,
                'team_id' => input.workspace_id
            };

            request.setBody(JSON.serialize(body));

            // Send message to Slack
            HttpResponse response = http.send(request);

            // Parse the JSON response
            Map<String, Object> responseBody = (Map<String, Object>)JSON.deserializeUntyped(response.getBody());

            // Check for success and process results
            if(response.getStatusCode() == 200 && responseBody.get('ok') == true) {
                output.is_success = true;
                output.message_ts = (String)responseBody.get('ts');
            } else {
                // Capture API error message if present
                output.error_message = 'API Error: ' + responseBody.get('error');
            }

        } catch(Exception e) {
            // Handle any exceptions (callout errors, parsing errors, etc)
            output.error_message = 'Error: ' + e.getMessage();
            System.debug('Error details: ' + e.getStackTraceString());
        }

        outputs.add(output);
    }

    return outputs;
}
```

## Options / Props

| Salesforce object | Settings |
| --- | --- |
| Auth. Provider | Type `Open ID Connect`, name `Slack`, the app's Client ID and Client Secret, authorize `https://slack.com/oauth/v2/authorize`, token `https://slack.com/api/oauth.v2.access` |
| External Credential | `OAuth 2.0`, `Browser Flow`, that auth provider; principal with `Named Principal`, sequence `1`, the manifest scopes |
| Named Credential | Label `Slack API`, name `Slack_API`, URL `https://slack.com/api`, external credential `Slack` |

| Action class | Slack methods |
| --- | --- |
| `GetSlackChannelAction` | `auth.teams.list` then `conversations.list` (follow `next_cursor`) |
| `SendSlackMessageAction` | `chat.postMessage` |

## Notes

- Prerequisite: connected Salesforce and Slack orgs and an editable Agentforce agent. Standard actions are documented in Salesforce's Slack Agent Actions.
- Add the auth provider's Callback URL under **OAuth & Permissions** redirect URLs. When authenticating, switch the workspace picker to an org-level install; a separate browser profile avoids login conflicts.
- Use `Named Principal` to share credentials (actions as the agent), `User Principal` to scope them per user.
- Grant External Credential Principal Access to the `Einstein Agent User` and `System Administrator` profiles, and Apex class access to `Einstein Agent User`.
- Development uses the Salesforce CLI and VS Code Salesforce extensions (OpenJDK 21 if Java is missing). Deploy with `SFDX: Deploy This Source to Org`.
- In Agentforce Assets create an agent action (Apex, Invocable Methods) per class, mark outputs `Show in conversation`, add both to a topic, and instruct it to look up channel IDs from names and drop a leading `#`.
- Deploy: install the Slack Platform Connector, enable Einstein Bots, add an API connection with the "Slack" connected app, activate the agent, then install it from Slack org settings under `Salesforce` > `Agentforce`. Only agents with `Agent` in the label are listed.
- Check HTTP status and the `ok` field, and return errors in the output object.
- The source's channel-lookup test script uses `workspaceName`, `channelName`, `errorMessage`, `channelId` and `numMembers`, while the class declares `workspace_name`, `channel_name`, `error_message`, `channel_id` and `num_members`. The send test text also repeats instructions meant for the lookup test.

## Related

- [AI on Slack overview](./agent-overview.md)
- [`chat.postMessage`](https://docs.slack.dev/reference/methods/chat.postmessage)
- [`conversations.list`](https://docs.slack.dev/reference/methods/conversations.list)
