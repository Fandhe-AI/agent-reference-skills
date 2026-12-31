---
source: https://docs.slack.dev/interactivity/adding-interactive-modals-to-home-tab
---

# Home tab with modals

Pattern: publish a Home tab with a button, open a modal on click, and republish the tab after submission.

## Signature / Usage

1. On `app_home_opened`, call `views.publish` with a view containing a button (`action_id`).
2. On the button click, use the payload's `trigger_id` with `views.open`.
3. On `view_submission`, save the input and call `views.publish` again.

On the interaction endpoint, verify the request signature first, answer every payload (button clicks and submissions) with HTTP 200 within 3 seconds, then branch on `type`.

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
- Omitted: the source's Express handler for `/slack/actions`, which skips signature verification and does not answer button clicks ([verifying requests](https://docs.slack.dev/authentication/verifying-requests-from-slack), [handling interactions](./user-interaction.md)).
- The tutorial's sample app (Stickies) is no longer maintained.

## Related

- [App Home](./app-home.md)
- [Modals](./modals.md)
