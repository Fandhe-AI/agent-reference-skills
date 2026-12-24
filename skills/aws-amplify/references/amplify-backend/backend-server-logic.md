---
source: https://docs.aws.amazon.com/amplify/latest/userguide/backend-server-logic.html
---

# Server-side logic

## Signature / Usage

Server-side logic is code that runs on a server, where your users can’t read or change it. Use it to handle payment webhooks, call third-party APIs with your own keys, call AI models, and run background and scheduled jobs.

### Where your code runs

You have two options for server-side logic. Choose which option to use based on your use case:
- **Server code in your app** – Route handlers and other server code in your framework, such as a Next.js route handler. It deploys with your app. Use it for requests from your website.
- **AWS Lambda functions** – Functions that you deploy to your AWS account with their own tools, such as the AWS Serverless Application Model (AWS SAM). Use them for jobs that run on a schedule, react to events from other AWS services, or run for longer than a request from your website.

### How your code calls the backend

Both kinds of code call the Amplify backend with the backend client SDK, in one of two ways:
- **As the signed-in user** – Your code sends the user’s token with each request. The data API returns and changes only the rows allowed by the row-level security (RLS) policies that you configured. For more information, see [Secure your data](https://docs.aws.amazon.com/amplify/latest/userguide/backend-rls.html).
- **With full access** – Your code signs each request with AWS credentials and runs as `service_role`, with access to every row. For more information, see [API keys and roles](https://docs.aws.amazon.com/amplify/latest/userguide/backend-keys.html).

Snippet taken from https://docs.aws.amazon.com/amplify/latest/userguide/backend-server-code.html

```typescript
import { createClient } from '@aws-amplifygen3/backend-client-js'

const asUser = createClient(process.env.AMPLIFY_BACKEND_URL!, process.env.AMPLIFY_BACKEND_PUBLISHABLE_KEY!, {
  webTokenProvider: () => token, // the user's token
})
const { data, error } = await asUser.from('notes').select('id, body')
```

To add and deploy server-side logic, see the following pages:
- **[Add server code to your app](https://docs.aws.amazon.com/amplify/latest/userguide/backend-server-code.html)** – Call the backend from a route handler, with full access or as the signed-in user.
- **[Connect an AWS Lambda function](https://docs.aws.amazon.com/amplify/latest/userguide/backend-lambda.html)** – Give a function access to a backend branch, and call it from your app.
- **[Deploy functions with your app](https://docs.aws.amazon.com/amplify/latest/userguide/backend-lambda-deploy.html)** – Deploy one function for each environment, in step with your app.
- **[Run a function on a schedule](https://docs.aws.amazon.com/amplify/latest/userguide/backend-lambda-schedule.html)** – Run a job at a set rate with Amazon EventBridge Scheduler.

To store your users' files in Amazon S3, with access decided by your RLS policies, see [How to perform user access control with the backend](https://docs.aws.amazon.com/amplify/latest/userguide/integrations-amazon-s3.html#integrations-s3-access-control).

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/backend-server-logic.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/backend-server-logic.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Snippet taken from https://docs.aws.amazon.com/amplify/latest/userguide/backend-server-code.html (retrieved 2026-12-24): the source page has no code, so the example that calls the backend as the signed-in user with `webTokenProvider` is borrowed: this page describes that way of calling the backend.
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; spaces just inside emphasis markers (`** text **`) are removed; links, including in-page links, are written as absolute URLs of the official pages; the wording is unchanged.

## Related

- [README](./README.md)
- [Secure your data](./backend-rls.md)
- [API keys and roles](./backend-keys.md)
- [Add server code to your app](./backend-server-code.md)
- [Connect an AWS Lambda function](./backend-lambda.md)
- [Deploy functions with your app](./backend-lambda-deploy.md)
- [Run a function on a schedule](./backend-lambda-schedule.md)
- [Amazon S3](../integrations/integrations-amazon-s3.md)
