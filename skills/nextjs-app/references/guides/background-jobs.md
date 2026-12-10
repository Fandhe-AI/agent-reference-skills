# Background Jobs

Run work outside the request: `after` for best-effort side effects, or Workflow SDK (`workflow` package) for durable background jobs and long-running tasks.

## Signature / Usage

```ts filename="app/api/posts/route.ts"
import { after } from 'next/server'
import { db } from '@/lib/db'
import { logEvent } from '@/lib/analytics'

export async function POST(request: Request) {
  const post = await db.post.create({ data: await request.json() })

  after(async () => {
    await logEvent('post_created', { postId: post.id })
  })

  return Response.json(post)
}
```

```ts filename="workflows/onboarding.ts"
import { sleep } from 'workflow'
import { db } from '@/lib/db'
import { sendEmail } from '@/lib/email'

export async function onboardUser(email: string) {
  'use workflow'

  const user = await createUser(email)
  await sendWelcomeEmail(user.email)

  // Pauses the workflow without using any compute
  await sleep('3d')

  await sendFollowUpEmail(user.email)

  return { userId: user.id }
}

async function createUser(email: string) {
  'use step'
  // Upsert, so a retry after a lost result reuses the same user
  return db.user.upsert({
    where: { email },
    create: { email },
    update: {},
  })
}

async function sendWelcomeEmail(email: string) {
  'use step'
  // If the email provider fails, this step is retried
  await sendEmail({ to: email, template: 'welcome' })
}

async function sendFollowUpEmail(email: string) {
  'use step'
  await sendEmail({ to: email, template: 'follow-up' })
}
```

```ts filename="next.config.ts"
import type { NextConfig } from 'next'
import { withWorkflow } from 'workflow/next'

const nextConfig: NextConfig = {
  // Your Next.js config
}

export default withWorkflow(nextConfig)
```

```ts filename="app/api/signup/route.ts"
import { start } from 'workflow/api'
import { onboardUser } from '@/workflows/onboarding'

export async function POST(request: Request) {
  const { email } = await request.json()
  const run = await start(onboardUser, [email])

  return Response.json({ runId: run.runId })
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `after(callback)` | `next/server` | Runs a callback after the response is sent, in the same request; best-effort, up to the route's `maxDuration` |
| `'use workflow'` | directive | Marks the function that coordinates the job (runs in a deterministic Node.js VM inside your app and is replayed to restore state) |
| `'use step'` | directive | Marks each unit of work; runs with full Node.js access and its result is saved when it completes |
| `withWorkflow(nextConfig)` | `workflow/next` | Wraps the Next.js config; compiles workflows and adds the routes that run them under `/.well-known/workflow/` |
| `start(workflow, args)` | `workflow/api` | Adds a job to the queue and returns `{ runId }` right away |
| `getRun(runId)` | `workflow/api` | Looks up a run (`run.exists`, `run.status`, `run.getReadable()`) |
| `createHook({ token })` / `resumeHook(token, data)` | `workflow` / `workflow/api` | Pause a workflow until an outside event; resume from a Server Function |
| `sleep(duration)` | `workflow` | Pauses the workflow without using compute (e.g. `'3d'`) |
| `FatalError` | `workflow` | Throw in a step to stop it from retrying |
| `WORKFLOW_TARGET_WORLD` | env var | Selects the World (storage and queue backend) outside Vercel |

## Notes

- Source: https://nextjs.org/docs/app/guides/background-jobs (v16.5.1)
- Choosing: `after` runs in the same request and the work is lost if the callback throws, the request reaches `maxDuration`, or the instance crashes, scales down, or is replaced by a deployment; Workflow SDK runs on a queue, retries failed steps without repeating completed ones, resumes from the last completed step, records every run, step, retry, and sleep, and can run for minutes, days, or months. Rule of thumb: if losing the work would be a bug, use a workflow.
- Install with `npm install workflow` (or pnpm / yarn / bun equivalents), then wrap the config with `withWorkflow`. If the app has a Proxy, exclude `/.well-known/workflow/` from its matcher, e.g. `'/((?!_next/static|_next/image|favicon.ico|.well-known/workflow/).*)'`. `withWorkflow` processes the directives at build time and the output runs like any other Route Handler, so you can deploy anywhere Next.js runs.
- Keep side effects (database calls, network requests) in steps. Each step runs within a single function invocation, so split work longer than the platform's maximum function duration into several steps. Workflow arguments and step results are saved, so they must be serializable. A step can run more than once (for example if it fails after writing to the database but before its result is saved), so make steps idempotent.
- `start` can be called from a Route Handler or a Server Function; it does not wait for the workflow to finish. To send progress to the UI, write to the run's stream from a step and read it with `run.getReadable()`.
- Waiting for an event: create a hook with a token you can reconstruct (e.g. `refund:${orderId}`), `await` it in the workflow, and resume it from a Server Function with `resumeHook`. The token identifies the run but does not authorize the caller, so verify the user (e.g. an admin check) first. For HTTP requests from another service use a webhook.
- Inspect runs during development with `npx workflow web` while `next dev` runs; on Vercel runs appear in the project dashboard.
- Deploying: Workflow SDK stores runs and queues jobs in a pluggable backend called a World, separate from your deployment adapter. Vercel needs no configuration (Vercel Workflow). A Node.js server or Docker container uses the Postgres World, whose worker needs a long-running process started from `instrumentation.ts`; its workflow execution route is unauthenticated by default, so restrict access at your ingress or reverse proxy before exposing the app publicly. Serverless platforms need a World whose queue calls your app over HTTP. Outside Vercel the local World (filesystem, meant for development) is used unless you set one.
- The Workflow SDK (`workflow` package) is a separate project (workflow-sdk.dev); its signatures here come from the Next.js guide only and were not checked against the package's types (not verified for the SDK itself).

## Related

- [after](../api-reference/functions/after.md)
- [Instrumentation](./instrumentation.md)
- [Self-Hosting](./self-hosting.md)
