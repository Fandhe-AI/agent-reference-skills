---
source: https://github.com/firebase/functions-samples/blob/main/Node/testlab-to-slack/functions/index.js
---

# Test Lab results to Slack

Post the result of each completed Test Lab matrix to a Slack channel with a 2nd gen function.

## Signature / Usage

### 1. Store the webhook URL

```bash
firebase functions:secrets:set SLACK_WEBHOOK_URL
```

### 2. Function

Adapted (not in the official docs): the Slack response is checked and read as text, because incoming webhooks answer with the plain text `ok`, on which the `response.json()` call of the official sample fails.

```javascript
const {onTestMatrixCompleted} = require("firebase-functions/testLab");
const {logger} = require("firebase-functions");

async function postToSlack(title, details) {
  const response = await fetch(process.env.SLACK_WEBHOOK_URL, {
    method: "post",
    body: JSON.stringify({
      blocks: [
        {type: "section", text: {type: "mrkdwn", text: title}},
        {type: "divider"},
        {type: "section", text: {type: "mrkdwn", text: details}},
      ],
    }),
    headers: {"Content-Type": "application/json"},
  });
  const body = await response.text();
  if (!response.ok) {
    throw new Error(`Slack returned ${response.status}: ${body}`);
  }
}

function getSlackmoji(term) {
  switch (term) {
    case "SUCCESS":
      return ":tada:";
    case "FAILURE":
      return ":broken_heart:";
    case "INCONCLUSIVE":
      return ":question:";
    case "SKIPPED":
      return ":arrow_heading_down:";
    case "FINISHED":
      return ":white_check_mark:";
    case "ERROR":
      return ":red_circle:";
    case "INVALID":
      return ":large_orange_diamond:";
    default:
      return "";
  }
}

exports.posttestresultstoslack = onTestMatrixCompleted(
  {secrets: ["SLACK_WEBHOOK_URL"]},
  async (event) => {
    const {testMatrixId, state, outcomeSummary} = event.data;

    const title = `${getSlackmoji(state)} ${getSlackmoji(
      outcomeSummary,
    )} ${testMatrixId}`;
    const details = `Status: *${state}* ${getSlackmoji(
      state,
    )}\nOutcome: *${outcomeSummary}* ${getSlackmoji(outcomeSummary)}`;

    await postToSlack(title, details);
    logger.log(`Posted test matrix ${testMatrixId} to Slack`);
  },
);
```

### 3. Deploy

```bash
firebase deploy --only functions:posttestresultstoslack
```

## Notes

- The webhook URL is a credential. Keep it in Secret Manager as above, not in the code.
- Test Lab shuts down on September 30, 2027, and the trigger is marked as alpha. See [Migrate](../references/test-lab/migrate.md).
- The function was checked against the `firebase-functions` 7.4.1 types but not run. The Slack behavior is documented in [incoming webhooks](https://docs.slack.dev/messaging/sending-messages-using-incoming-webhooks/).
- Source: https://github.com/firebase/functions-samples/blob/main/Node/testlab-to-slack/functions/index.js (retrieved 2026-12-23; Apache 2.0)

## Related

- [Extend Test Lab with Cloud Functions](../references/test-lab/extend-with-functions.md)
