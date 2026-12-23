# Inngest compute

Deploy your Inngest app with one command. Inngest runs it for you.

## Signature / Usage

> **Callout:** **Early access.** Inngest compute is only available to select new accounts. If you'd like to try it, ask through [Inngest support](https://app.inngest.com/support) or email [support@inngest.com](mailto:support@inngest.com).

With Inngest compute, you don't need a server or a cloud account to run your functions. Run `inngest deploy` in your app's folder: the CLI builds your app's Docker image on your machine and uploads it. Inngest then runs the image and syncs its functions. Your app shows up on the **Apps** page like any other app, and its runs look the same.

> **Callout:** **Inngest functions only, no public URL.** Inngest compute runs your app's Inngest functions and nothing else. Your app gets no public URL, and nothing on the internet can reach it, so it can't host a website, an API, or a webhook endpoint. It can make outbound requests, such as to your database or another API. To start its functions from outside, [send events](https://www.inngest.com/docs-markdown/durable-execution/guides-and-advanced/events-and-triggers/send-events) to Inngest.

```bash
npx inngest-cli@latest deploy
```

### How it works

1. **Describe your app in `inngest.toml`.** One file in your project root names the app and says how Inngest runs it.
2. **Run `inngest deploy`.** The CLI builds a `linux/amd64` image with Docker, uploads it, and waits until Inngest has built it. For a serve app, it also waits until the app's functions sync.
3. **Inngest runs your app.** It starts the app on a private network, syncs its functions, and sets your environment's signing key in the app, so you don't set any keys yourself. It also sets the [secrets](./compute-reference.md#secrets) you list, such as a database URL.
4. **Deploy again to update it.** Each deploy replaces the app's previous version.

Inngest compute runs an app in one of two ways. You pick one in `inngest.toml`:

| | Serve | Connect |
| --- | --- | --- |
| Your app | An HTTP server with the SDK's `serve()` handler. Only Inngest calls it, from inside the app's machine. | A worker that calls the SDK's `connect()` |
| When it runs | Only while there are steps to run. It scales to zero when it's idle. | All the time, with the number of workers you set |
| Start-up | The first step after the app is idle waits a few seconds for it to start | Workers are already running |
| Compute usage | Only while it runs | Always, so it uses a free account's monthly compute in about four days |
| Start with | [Quick start](#quick-start) | [Connect apps](./compute-connect.md) |

Use serve unless you need a worker that runs all the time.

### Guides

**Quick start**: [Go from a new account to a running function in about 10 minutes.](#quick-start)

**Connect apps**: [Run workers that stay connected to Inngest.](./compute-connect.md)

**Limits and usage**: [Machine sizes, the monthly free compute, and what happens when you use it up.](./compute-limits.md)

**inngest deploy and inngest.toml**: [Every command option and setting, and secrets.](./compute-reference.md)

**Troubleshooting**: [Fix common errors.](./compute-troubleshooting.md)

### Who can use it

During early access, Inngest compute is available to select new accounts. Accounts created before early access began, and accounts created through the Vercel or DigitalOcean marketplace, don't have it. Before an account's first deploy, an account admin verifies it once with an email address, a US mobile number, and a US credit or debit card. The [quick start](#first-deploy-verify-your-account) walks through it.

### Deploy somewhere else

To run your app on your own servers or another host instead, see [Serve](https://www.inngest.com/docs-markdown/durable-execution/deploying-functions/serve), [Connect](https://www.inngest.com/docs-markdown/durable-execution/deploying-functions/connect), and [Platforms](https://www.inngest.com/docs-markdown/durable-execution/deploying-functions/platforms).

### Quick start

Go from a new Inngest account to a function running on Inngest compute in about 10 minutes.

> **Callout:** **Early access.** Inngest compute is only available to select new accounts. If your account doesn't have it and you'd like to try it, ask through [Inngest support](https://app.inngest.com/support) or email [support@inngest.com](mailto:support@inngest.com).

You'll make a small Node.js app with one function, deploy it with one command, and run it from the Inngest dashboard. Inngest runs the app for you, so you don't need a server or a cloud account.

> **Callout:** **Inngest functions only, no public URL.** Inngest compute runs your app's Inngest functions and nothing else. Your app gets no public URL, and nothing on the internet can reach it, so it can't host a website, an API, or a webhook endpoint. It can make outbound requests, such as to your database or another API. Give it the database URL or API key with [secrets](./compute-reference.md#secrets). To start its functions from outside, [send events](https://www.inngest.com/docs-markdown/durable-execution/guides-and-advanced/events-and-triggers/send-events) to Inngest.

#### Before you start

You need:

- **An Inngest account with early access.** [Sign up](https://www.inngest.com/sign-up) if you don't have one. Only select new accounts have it during early access. The CLI only checks access after it builds your image, so if you're not sure your account has it, ask [Inngest support](https://app.inngest.com/support) first.
- **An account admin who can verify the account once.** Verification takes a few minutes and needs an email address, a US mobile number, and a US credit or debit card. Verifying doesn't charge the card.
- **Docker**, such as [Docker Desktop](https://www.docker.com/products/docker-desktop/), installed and running. The CLI builds your app's image on your machine.
- **Node.js 20 or newer**, so you can run `npx`. `npx inngest-cli@latest` runs the newest Inngest CLI. If you use an `inngest` you installed another way, it must be 1.57.0 or newer; check with `inngest version`.

#### 1. Create an app

Make a folder for the app and go into it:

```bash
mkdir hello-compute
cd hello-compute
```

Add these four files to the folder.

`package.json` lists the Inngest SDK:

```json
{
  "name": "hello-compute",
  "private": true,
  "type": "module",
  "dependencies": {
    "inngest": "^4.27.0"
  }
}
```

`index.js` is the app. It has one function and serves it over HTTP at `/api/inngest` on port 8080:

```js
import http from "node:http";
import { Inngest } from "inngest";
import { serve } from "inngest/node";

const inngest = new Inngest({ id: "hello-compute" });

const hello = inngest.createFunction(
  { id: "hello", triggers: [{ event: "demo/hello" }] },
  async ({ event, step }) => {
    return await step.run("say-hi", async () => {
      return { message: `Hello, ${event.data?.name ?? "there"}!` };
    });
  },
);

const handler = serve({ client: inngest, functions: [hello] });

http
  .createServer((req, res) => {
    if (req.url.startsWith("/api/inngest")) return handler(req, res);
    res.statusCode = 404;
    res.end();
  })
  .listen(8080, () => console.log("hello-compute listening on :8080"));
```

`Dockerfile` builds the app's image:

```docker
FROM node:22-bookworm-slim
WORKDIR /app
COPY package.json ./
RUN npm install --omit=dev --no-audit --no-fund
COPY index.js ./
EXPOSE 8080
CMD ["node", "index.js"]
```

`inngest.toml` tells `inngest deploy` how Inngest runs the app:

```toml
[apps.hello-compute]
serve = { port = 8080, path = "/api/inngest" }
```

This is a normal Inngest app with a `serve()` endpoint, the same as one you'd host yourself. The `serve` line tells Inngest where the handler is inside the app's machine: port 8080, at `/api/inngest`. The port isn't published to the internet. Inngest delivers each step to the app over a connection the machine opens to Inngest. The app name in `[apps.hello-compute]` matches the ID in `new Inngest({ id: "hello-compute" })`. Keep them the same.

You don't set a signing key. Inngest sets `INNGEST_SIGNING_KEY` in the app when it runs it.

> **Callout:** If you run `inngest deploy` in a folder without `inngest.toml`, the CLI asks a few questions and writes the file for you.

#### 2. Deploy

From the `hello-compute` folder, run:

```bash
npx inngest-cli@latest deploy
```

The first time you deploy, the CLI prints `Log in to deploy to Inngest Compute.` and logs you in. It opens your browser, where you choose your account and select **Approve access** on the **Inngest Compute** card. That gives the CLI access to your **Production** environment, for deploys and for other CLI commands such as `inngest api`. To grant less, select **Customize permissions** instead. If the browser doesn't open, the CLI prints a link and a code for you to open yourself. Once you approve, it prints a line like `Logged in to My Company with access to Production. Session expires ...` and continues the deploy. Later deploys reuse the login until it expires.

The CLI then builds the image with Docker, uploads it, waits while Inngest builds it, and then waits until Inngest has started your app and synced its functions. The output looks like this:

```text
Building app hello-compute from ./Dockerfile...

(Docker's build output)
Exporting image inngest-deploy:hello-compute-3f2a9c1d8e7b6a50...

Uploading app hello-compute (149584384 bytes) for deploy 5b1e0c7a-...

Inngest is building app hello-compute in deploy 5b1e0c7a-...
  still waiting (30s)

Built.  Inngest is starting app hello-compute to sync its functions...

App hello-compute is synced and ready to run functions.
See the sync at https://app.inngest.com/env/production/apps/hello-compute/syncs?sync-id=...
```

- The first build takes the longest. The CLI builds for `linux/amd64`, so it's slower on an Apple silicon Mac.
- While it waits, the CLI prints `still waiting` every 30 seconds. That's normal.
- When the command ends with `is synced and ready to run functions`, your function is ready to run. If the sync fails, the command fails with `app hello-compute did not sync:` and the reason. See [Troubleshooting](./compute-troubleshooting.md#the-app-doesnt-sync).

##### First deploy: verify your account

If your account isn't verified yet, the deploy stops after the build with a link:

```text
This account must be verified before it can use compute or sandboxes. Verify at https://app.inngest.com/verify?account_id=...
```

Open the link while signed in as an account admin, and complete three checks:

1. **Email.** Your email address must be verified, and can't be from a disposable email service.
2. **Phone.** Inngest texts a code to a US mobile number. Landlines, VoIP numbers, and numbers outside the US aren't accepted.
3. **Card.** Add a US-issued credit or debit card. Your bank checks it, but verifying doesn't charge it. Prepaid cards aren't accepted. Inngest saves the card as the account's default payment method.

Each phone number and card can verify one account. If you can't verify with a US number or card, email [support@inngest.com](mailto:support@inngest.com).

Then run `npx inngest-cli@latest deploy` again. Docker reuses the image it already built, so the second deploy is faster.

If you see `Compute early access isn't available for this account yet` instead, your account isn't in early access yet. To ask for access, contact [Inngest support](https://app.inngest.com/support) or email [support@inngest.com](mailto:support@inngest.com).

#### 3. Run your function

1. Open the [Inngest dashboard](https://app.inngest.com/env/production/apps) and go to **Apps** in the **Production** environment. `hello-compute` is listed with its `hello` function.
2. Open the `hello` function and select **Invoke**.
3. Use this payload, then select **Invoke function**:

   ```json
   { "data": { "name": "Ada" } }
   ```

The run finishes with this output:

```json
{ "message": "Hello, Ada!" }
```

You can also trigger the function by sending a `demo/hello` event from the dashboard or from your code.

The first run takes a few seconds longer, while Inngest starts your app. Runs right after it start quickly. When the app has had no work for a short time, Inngest stops it, so it uses no compute until the next run.

#### 4. Change it and deploy again

Change the message in `index.js`, then deploy again:

```bash
npx inngest-cli@latest deploy
```

Each deploy replaces the app's previous version. Once the running copy of the old version stops, usually within a minute of the deploy, new runs use the new code. To update a hosted app, always deploy again. Don't resync it from the dashboard.

## Notes

- Early access: Inngest compute is only available to select new accounts.
- It runs Inngest functions only. The app gets no public URL, so it cannot serve a website, an API, or a webhook endpoint.
- `inngest deploy` needs Inngest CLI 1.57.0 or newer; `secrets` needs CLI 1.59.0 or newer.
- The npm package `inngest-cli` requires Node 22 or later from 1.58.1 (https://github.com/inngest/inngest/releases/tag/v1.58.1), although the quick start says Node.js 20 or newer.
- Source: https://www.inngest.com/docs-markdown/durable-execution/deploying-functions/inngest-compute and https://www.inngest.com/docs-markdown/durable-execution/deploying-functions/inngest-compute/quick-start (retrieved 2026-12-24)

## Related

- [Connect apps on Inngest compute](./compute-connect.md)
- [inngest deploy and inngest.toml](./compute-reference.md)
- [Compute limits and usage](./compute-limits.md)
- [Troubleshooting Inngest compute](./compute-troubleshooting.md)
- [Connect (Workers)](./connect.md)
