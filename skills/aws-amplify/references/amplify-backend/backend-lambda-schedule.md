---
source: https://docs.aws.amazon.com/amplify/latest/userguide/backend-lambda-schedule.html
---

# Run a function on a schedule

## Signature / Usage

To run a job at a set rate, such as a nightly report or a cleanup of old rows, invoke an AWS Lambda function from Amazon EventBridge Scheduler. A scheduled run has no signed-in user, so the function calls the Amplify backend with full access. For more information, see [What is Amazon EventBridge Scheduler?](https://docs.aws.amazon.com/scheduler/latest/UserGuide/what-is-scheduler.html) in the Amazon EventBridge Scheduler User Guide.

Before you start, connect the function to a backend branch. For more information, see [Connect an AWS Lambda function](https://docs.aws.amazon.com/amplify/latest/userguide/backend-lambda.html).

### Write the job

Create the client with `awsCredentialsProvider` and no publishable key. The SDK signs each request with the credentials of the function’s execution role, and the job runs as `service_role`, with access to every row. For the roles, see [API keys and roles](https://docs.aws.amazon.com/amplify/latest/userguide/backend-keys.html).

The following job counts the rows in the `notes` table and writes the count to the function’s log:

Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/backend-lambda.html

> With `AuthType: NONE`, anyone can call the URL. The URL is safe when the function acts as the signed-in user for every URL request: it answers 401 to a request without a valid token, and each query that it makes with a user’s token runs under the RLS policies that you configured. Use the full-access client only for events that aren’t URL requests, such as a schedule.

Adapted (not in the official docs): the handler answers 403 to a function URL request before it uses the full-access client.

```javascript
// functions/notes-report/index.mjs
import { createClient } from '@aws-amplifygen3/backend-client-js'
import { fromNodeProviderChain } from '@aws-sdk/credential-providers'

const admin = createClient(process.env.AMPLIFY_BACKEND_URL, {
  awsCredentialsProvider: fromNodeProviderChain(),
})

export const handler = async (event) => {
  if (event.requestContext?.http) return { statusCode: 403, body: JSON.stringify({ error: 'Forbidden' }) } // a function URL request
  const { count, error } = await admin.from('notes').select('*', { count: 'exact', head: true })
  if (error) throw new Error(`${error.code}: ${error.message}`)
  console.log(JSON.stringify({ totalNotes: count }))
  return { totalNotes: count }
}
```

### Add the schedule

In the function’s AWS Serverless Application Model (AWS SAM) template, add a `ScheduleV2` event to the function’s `Events`:

```yaml
# functions/template.yaml, under the function's Properties
Events:
  Daily:
    Type: ScheduleV2
    Properties:
      ScheduleExpression: rate(1 day)
```

AWS SAM creates the schedule and the IAM role that EventBridge Scheduler uses to invoke the function. For the rate and cron expressions, see [Schedule types on EventBridge Scheduler](https://docs.aws.amazon.com/scheduler/latest/UserGuide/schedule-types.html). For the event’s other properties, see [ScheduleV2](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-function-schedulev2.html) in the AWS SAM Developer Guide.

Deploy the template with `sam deploy`, once for each environment. Each environment’s schedule runs the job against that environment’s backend branch. For more information, see [Deploy functions with your app](https://docs.aws.amazon.com/amplify/latest/userguide/backend-lambda-deploy.html).

### Test the job

To run the job once without waiting for the schedule, run the following command. Replace `my-app-functions-preview-NotesReport-EXAMPLE` with the `FunctionName` output of your stack.

```bash
aws lambda invoke --function-name my-app-functions-preview-NotesReport-EXAMPLE \
  --cli-binary-format raw-in-base64-out --payload '{}' out.json
cat out.json
```

You should see the job’s result, such as `{"totalNotes":3}`.

### Read the job’s logs

Run the following command to show the function’s log events from the last hour:

```bash
aws logs tail /aws/lambda/my-app-functions-preview-NotesReport-EXAMPLE --since 1h --format short
```

Each run writes a line such as `{"totalNotes":3}`. A failed run writes the error code and message that the job threw. To show new runs as they happen, add `--follow`. For more information, see [Using CloudWatch Logs with Lambda](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-cloudwatchlogs.html) in the AWS Lambda Developer Guide.

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/backend-lambda-schedule.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/backend-lambda-schedule.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/backend-lambda.html (retrieved 2026-12-24): the text about `AuthType: NONE` and the full-access client is added before the full-access handler.
- Adapted (not in the official docs): the handler answers 403 to an event that has `requestContext.http`. The template on https://docs.aws.amazon.com/amplify/latest/userguide/backend-lambda-deploy.html gives the function a URL with `AuthType: NONE`, and https://docs.aws.amazon.com/amplify/latest/userguide/backend-lambda.html (retrieved 2026-12-24) says that a request to the function URL has `requestContext.http` in its event, and to use the full-access client only for events that aren’t URL requests.
- Mechanical change: heading levels are shifted under the template sections; links, including in-page links, are written as absolute URLs of the official pages; apart from the changes above, the wording is unchanged.

## Related

- [README](./README.md)
- [Connect an AWS Lambda function](./backend-lambda.md)
- [API keys and roles](./backend-keys.md)
- [Deploy functions with your app](./backend-lambda-deploy.md)
