---
source: https://docs.slack.dev/tools/bolt-js/deployments/aws-lambda
---

# Deploying to AWS Lambda

Run a Bolt app on Lambda with `AwsLambdaReceiver` and the Serverless Framework.

## Signature / Usage

```javascript
import { App, AwsLambdaReceiver } from '@slack/bolt';

// Initialize your custom receiver
const awsLambdaReceiver = new AwsLambdaReceiver({
  signingSecret: process.env.SLACK_SIGNING_SECRET,
});

// Initializes your app with your bot token and the AWS Lambda ready receiver
const app = new App({
  token: process.env.SLACK_BOT_TOKEN,
  receiver: awsLambdaReceiver,
});

// Handle the Lambda function event
export const handler = async (event, context, callback) => {
  const handler = await awsLambdaReceiver.start();
  return handler(event, context, callback);
};
```

`serverless.yml`:

```yaml
service: serverless-bolt-js
frameworkVersion: "4"
provider:
  name: aws
  runtime: nodejs22.x
  environment:
    SLACK_SIGNING_SECRET: ${env:SLACK_SIGNING_SECRET}
    SLACK_BOT_TOKEN: ${env:SLACK_BOT_TOKEN}
functions:
  slack:
    handler: app.handler
    events:
      - http:
          path: slack/events
          method: post
plugins:
  - serverless-offline
```

Local run and deploy:

```shell
npm install --save-dev serverless-offline
```

```zsh
serverless offline --noPrependStageInUrl
```

```shell
serverless deploy
```

## Notes

- Remove `socketMode` and `appToken` from a Socket Mode sample first.
- `AwsLambdaReceiver` lets you omit `processBeforeResponse`. To add OAuth on Lambda, use `ExpressReceiver` with `processBeforeResponse: true` instead.
- Set the deployed endpoint (ending in `/slack/events`) as the Request URL under both **Interactivity & Shortcuts** and **Event Subscriptions**.
- Local testing tunnels to port 3000, for example with `ngrok http 3000`.
- Single-function redeploy: `serverless deploy function -f my-function`.
- Prerequisites: an AWS account and a configured AWS CLI profile (`aws configure`).

## Related

- [Deferring initialization](./deferring-initialization.md)
- [Receiver options](./api-receivers.md)
