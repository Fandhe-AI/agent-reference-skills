---
source: https://docs.slack.dev/interactivity/adding-interactive-modals-to-home-tab
---

# Home tab with modals

Pattern: publish a Home tab with a button, open a modal on click, and republish the tab after submission.

## Signature / Usage

1. On `app_home_opened`, call `views.publish` with a view containing a button (`action_id`).
2. On the button click, use the payload's `trigger_id` with `views.open`.
3. On `view_submission`, save the input and call `views.publish` again.

Interaction endpoint (raw HTTP with Express):

```js
app.post('/slack/actions', async(req, res) => {
  //console.log(JSON.parse(req.body.payload));
  const { token, trigger_id, user, actions, type } = JSON.parse(req.body.payload);
  // Button with "add_" action_id clicked --
  if(actions && actions[0].action_id.match(/add_/)) {
    // Open a modal window with forms to be submitted by a user
    appHome.openModal(trigger_id);
  } 
  // Modal forms submitted --
  else if(type === 'view_submission') {
    res.send(''); // Make sure to respond to the server to avoid an error
    const ts = new Date();
    const { user, view } = JSON.parse(req.body.payload);
    const data = {
      timestamp: ts.toLocaleString(),
      note: view.state.values.note01.content.value,
      color: view.state.values.note02.color.selected_option.value
    }
    appHome.displayHome(user.id, data);
  }
});
```

Publishing with form-encoded arguments:

```js
const displayHome = async(user, data) => {
  const args = {
    token: process.env.SLACK_BOT_TOKEN,
    user_id: user,
    view: await updateView(user)
  };
  const result = await axios.post('/views.publish', qs.stringify(args));
};
```

## Notes

- Submitted values are read from `view.state.values.<block_id>.<action_id>`; selects expose `selected_option.value`.
- With form encoding, `view` is passed as a JSON string.
- The source sample acknowledges only the submission branch; a button click also needs an HTTP 200 within 3 seconds ([handling interactions](./user-interaction.md)).
- The source sample verifies the signing secret only on the events endpoint, not on `/slack/actions`; verify every incoming request ([verifying requests](https://docs.slack.dev/authentication/verifying-requests-from-slack)).
- The tutorial's sample app (Stickies) is no longer maintained.

## Related

- [App Home](./app-home.md)
- [Modals](./modals.md)
