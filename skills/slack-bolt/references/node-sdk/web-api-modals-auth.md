---
source: https://docs.slack.dev/tools/node-slack-sdk/web-api
---

# Modals, OAuth exchange and Sign in with Slack

Common `WebClient` flows for `views.*`, `oauth.v2.access` and OpenID Connect.

## Signature / Usage

Open a modal with a `trigger_id` from a slash command, button or other interaction (excerpt: `web` and `trigger` are defined elsewhere):

```javascript
  const result = await web.views.open({
    trigger_id: trigger,
    view: {
      type: 'modal',
      callback_id: 'view_identifier',
      title: {
        type: 'plain_text',
        text: 'Modal title'
      },
      submit: {
        type: 'plain_text',
        text: 'Submit'
      },
      blocks: [
        {
          type: 'input',
          label: {
            type: 'plain_text',
            text: 'Input label'
          },
          element: {
            type: 'plain_text_input',
            action_id: 'value_indentifier'
          }
        }
      ]
    }
  });
```

Exchange the OAuth `code` for a token (this call needs no token; excerpt: `clientId`, `clientSecret` and `code` are defined elsewhere):

```javascript
  const result = await (new WebClient()).oauth.v2.access({
    client_id: clientId,
    client_secret: clientSecret,
    code
  });
```

## Options / Props

| Method | Use |
| --- | --- |
| `views.open` | Open a modal; the root view ID is `result.view.id` |
| `views.update` | Update an open modal by `view_id` |
| `oauth.v2.access` | Exchange the authorization grant for an access token |
| `openid.connect.token` | Sign in with Slack |
| `openid.connect.userInfo` | Sign in with Slack |

## Notes

- Store the access token from the exchange in your database; [`@slack/oauth`](./oauth.md) handles the whole flow and does not support Sign in with Slack.
- The source `views.update` sample is missing a comma after `view_id: vid`.
- See the [Sign in with Slack](https://docs.slack.dev/authentication/sign-in-with-slack) documentation.

## Related

- [WebClient](./web-api.md)
- [OAuth](./oauth.md)
