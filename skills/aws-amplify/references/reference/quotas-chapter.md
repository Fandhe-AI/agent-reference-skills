---
source: https://docs.aws.amazon.com/amplify/latest/userguide/quotas-chapter.html
---

# Quotas for AWS Amplify

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

Your AWS account has default quotas, formerly referred to as limits, for each AWS service. Unless otherwise noted, each quota is Region-specific. You can request increases for some quotas, and other quotas cannot be increased.

New AWS accounts have reduced apps, concurrent deployments, max build time, backends, and branches quotas. Your starting quotas for apps, concurrent deployments, build time, backends, and branches depend on your account’s standing and may increase automatically over time. You can request an increase for configurable quotas, and the Amplify team reviews each request.

Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/security_iam_backend.html

> **Revoking a branch’s only publishable key breaks anonymous access** until you create and deploy a replacement. To rotate, run `aws amplifygen3 deploy --create-publishable-key` first, move every client that holds the old key to the new one, then revoke the old key.

Your AWS account has the following quotas related to AWS Amplify:

| Resource | Name | Value | Configurable | Description | 
| --- | --- | --- | --- | --- | 
| App | Max apps per account | Depends on your plan: up to 25 on the free Basic plan, 50 on Pro, and 100 on Pro Plus | Yes | Maximum number of apps that can exist under one account. | 
| App | Max request tokens per second per app | 1,000 | No | Most request tokens per second that one app can use. | 
| Deployment | Max concurrent deployments per account | Depends on your plan: up to 1 on the free Basic plan, 5 on Pro, and 10 on Pro Plus | Yes, on paid plans | Most deployments that can run at the same time across the account. A deployment past it waits in `Queued`, with the reason `AT_ACCOUNT_CONCURRENCY_LIMIT`, until another deployment of the account finishes. | 
| Custom Domains | Max custom domains per app | 100 | Yes | Most custom domain names that can be attached to a single app. | 
| Build | Max build time per app build | 1 hour | Yes | Wall-clock ceiling for a single app build before it times out. | 
| Environment | Max custom environments per app | Depends on your plan: 0 on the free Basic plan, 3 on Pro, and 8 on Pro Plus | Yes, on paid plans | Most custom (non-default) environments that can be created within an app. | 
| Environment | Max access control rules per environment | 1 | No | Most access control rules that one environment can have. | 
| Source Upload | Max source upload storage used (GB) | 50 | Yes | Total storage the account’s uploaded source artifacts may consume. | 
| Integrations | Max integrations per account | 100 | No | Most integrations that one account can have. | 
| Integrations | Max integration connections per environment | No fixed limit | Not applicable | In the scoped mode, the deployment’s session policy, which can be up to 2,048 bytes, limits how many integrations an environment can connect. | 
| Build | Max file size post extraction per build | 100 MB | No | Largest any single file may be after the uploaded archive is unpacked. | 
| Build | Max number of allowed extracted files per build | 10,000 files | No | Most files that may result from unpacking the uploaded archive. | 
| Build | Total extracted files size per build | 1 GB | No | Combined size cap of all files after extraction. | 
| Hosting Compute | Max memory per hosting compute function invocation | 2,048 MB | No | Memory ceiling for a single hosting-compute (SSR) function invocation. | 
| Hosting Compute | Max timeout per hosting compute function invocation | 60 sec | No | Longest a hosting-compute invocation may run before it is terminated. | 
| Hosting Compute | Max timeout per middleware function invocation | 10 sec | No | Longest a middleware invocation may run before it is terminated. | 
| Hosting Compute | Max package size per hosting compute function | 512 MB | No | Largest deployment package for a hosting-compute function. | 
| Deployment | Max retained successful deployments per environment | 50 | No | Each environment keeps at least its 50 newest successful deployments. An older successful deployment expires, except a deployment that a URL points to, which never expires. | 
| Hosting Compute | Max request size per SSR invocation | 6 MB | No | Largest request body a single SSR invocation accepts. | 
| Hosting Compute | Max ISR cached response size | 10 MB | No | Largest response that incremental static regeneration (ISR) can cache. | 
| Hosting Compute | Max ISR cache tags per response | 128 | No | Most cache tags that one ISR response can have. | 
| Hosting Compute | Max ISR cache tag length | 256 | No | Longest cache tag that an ISR response can use. | 
| Protected environments | Max protected environments per app | 10 | No | Most environments that can be marked "protected" per app. | 
| AuthZ (AVP) | Max authorization requests per second per environment | 200 | No | Sustained authorization request rate per environment, enforced by Amazon Verified Permissions (AVP). | 
| Identity providers | Max identity providers per app | 1 | No | An app can have one identity provider, which every environment uses. | 
| Backend | Max backends per app | 1 | No | An app has at most one backend, which serves every environment of the app. | 
| Backend | Max backends per account | Depends on your plan: up to 2 on the free Basic plan, 10 on Pro, and 20 on Pro Plus | Yes, on paid plans | Most backends that can exist under one account. A paused backend counts, and a backend that is being deleted doesn’t. | 
| Backend | Max branches per account | Depends on your plan: up to 10 on the free Basic plan, 40 on Pro, and 60 on Pro Plus | Yes, on paid plans | Most backend branches across every app and environment of the account, restored branches included. A deployment that needs a new branch over the quota fails with `BRANCH_LIMIT_EXCEEDED`. | 
| Backend | Max active publishable keys per branch | 5 | No | Most publishable keys that one branch can have active at once. Revoking a key with `aws amplifygen3 backend publishable-key revoke` frees its place. | 
| Backend | Max backend requests per second per branch | 500, or 1,000 for each BCU of the capacity ceiling when the ceiling is 2 BCUs or more | No | Request rate to one branch’s `/rest` and `/auth` endpoints. A request over it gets `429`, and `BackendThrottledCount` counts it. | 
| Backend | Max backend requests per second per account | 10,000, with bursts up to 20,000 | No | Request rate to every backend branch of the account together. A request over it gets `429`, and `BackendThrottledCount` counts it. | 
| Data API | Max rows per read | 1,000 | No | Most rows that one Data API read returns, whatever `limit` asks for. For how to read more rows, see [Read data](https://docs.aws.amazon.com/amplify/latest/userguide/backend-data-api-query.html). | 
| Data API | Max request body size | 10 MiB | No | Largest request body for `/rest`. A larger one gets `413` with `PAYLOAD_TOO_LARGE`. | 
| Data API | Max request body size for a signed request | 1 MiB | No | Largest request body for a request signed with AWS Signature Version 4, which runs as `service_role`. A larger one gets `413` with `PAYLOAD_TOO_LARGE`. | 
| Data API | Statement timeout for `anon`  | 3 sec | No | Longest a Data API query that runs as `anon` can run. A query past it gets `500`, and the response’s `code` is `57014`. | 
| Data API | Statement timeout for `authenticated`  | 8 sec | No | Longest a Data API query that runs as `authenticated` can run. A query past it gets `500`, and the response’s `code` is `57014`. | 
| Data API | Statement timeout for `service_role`  | 120 sec | No |  `service_role` has no timeout of its own, so a query that runs as it keeps the 120-second default of the login that the Data API connects as. A deployed backend ends the request with `504` after 60 seconds without a response, so the caller never gets the result of a longer query. | 
| Data API | Max time to respond | 60 sec | No | Longest a deployed backend waits for the Data API to start a response, and between the parts of one. A request past it gets `504` with `GATEWAY_TIMEOUT`, and the request may have been applied. | 
| Auth | Max request body size | 1 MiB | No | Largest request body for `/auth`. A larger one gets `413` with `PAYLOAD_TOO_LARGE`. | 
| Auth | Max trusted origins | 100 | No | Most entries in `trustedOrigins` in `backend.auth`. Your environment’s own URLs, its custom domains, and its recent preview URLs are trusted without an entry. | 
| Auth | Max auth emails per account per day | 100 | No | Most auth emails that the shared sender sends for one account in one Region and UTC day, across all its backends. With your own SMTP server in `platform.customEmail.smtp`, there’s no daily quota. | 
| Auth | Max requests for auth emails to one address per minute | 5 | Yes | Most requests for auth emails to one address in a one-minute window, counted from the window’s first request, from any client. A sixth request in the window is refused. A refused request gets `429` `over_request_rate_limit` with an `X-Retry-After` header, in seconds. The client SDK puts it in `error.retryAfter`. A request counts even when no email goes out, such as one for an address that has no account. The verification emails that sign-up and password sign-in send and the account deletion email don’t count toward it, and two-factor codes have a count of their own. Setting `"rateLimit": { "enabled": false }` in `backend.auth` turns this limit off with the per-client limits. | 
| Auth | Min time between password reset or verification emails to one address | 1 minute | No | The backend waits about a minute between password reset emails to the same address, and between verification emails sent by `resendVerificationEmail`, by sign-in, or by an email change. A sign-up’s verification email isn’t held back. When the backend runs on more than one server, which can happen under load, a second email can occasionally go out within the minute. `"rateLimit": { "enabled": false }` doesn’t turn off the one-minute wait. A request within the minute gets the same answer as a sent one, and the link in the earlier email still works. If the earlier email failed to send, the next request sends one at once. | 
| Auth | Max sign-in and sign-up requests per minute per client address | 600 | Yes | Requests from one client address to each sign-in, sign-up, or other credential check endpoint in 60 seconds. Each endpoint has its own count. To turn the limits off for a test backend, set `"rateLimit": { "enabled": false }` in `backend.auth`. | 
| Auth | Max requests per minute per client address to an endpoint that sends email | 100, or 300 with your own SMTP server | Yes | Requests from one client address to each endpoint that sends an auth email, in 60 seconds. | 
| Auth | Max requests per minute per client address to other auth endpoints | 6,000 | Yes | Requests from one client address to each other `/auth` endpoint, in 60 seconds. | 
| Auth | Max wrong second-factor codes per user | 10 | No | After 10 wrong two-factor codes in a row, or 10 tries at an emailed code in 15 minutes, the user’s code step is refused for up to 15 minutes. `rateLimit` doesn’t change this quota. | 
| Auth | Max email template file size | 1 MiB | No | Largest file in `email-templates/` that a deployment can carry. | 
| Auth | Max email template files per deployment | 138 | No | Most files in `email-templates/` that one deployment can carry, 16 MiB in total. That’s one file for each auth email flow and language. | 
| Database | Max connections per branch database | 150 at 1 BCU, 367 at 2 BCUs, 800 at 4 BCUs, 1,666 at 8 BCUs, and 1,956 at 10 BCUs or more | Yes | Most client connections to one branch’s database. A higher capacity ceiling allows more. A new connection past it fails with `53300`. | 
| Database | Max new direct connections per second per branch | 20, with bursts up to 100 | No | Rate of new direct (PostgreSQL protocol) connections to one branch’s database. | 
| Database | Max new direct connections per second per account | 200, with bursts up to 400 | No | Rate of new direct connections to every branch database of the account together. | 
| Database | Statement timeout for a direct connection | 30 min | Yes | Longest a query on a direct connection runs by default. A session can change its own timeout with `SET statement_timeout`. | 
| Database | Idle in transaction timeout for a direct connection | 10 min | Yes | Longest a direct connection can stay idle inside an open transaction by default before the database ends the session. | 
| Environment | Max total size of environment variables | 4 KB | No | Total size, written as JSON, of variable names and values. When you set a variable, every variable of the environment counts, those set with `--scope BACKEND` included, and a change over the limit is refused. In a deployment, the limit covers your variables other than `BACKEND` ones, plus the backend variables that the deployment adds for an app with a backend. A deployment over it fails with `BINDING_RESOLUTION_FAILED`. | 
| Regions | Regions with backends | US East (N. Virginia), US East (Ohio), US West (Oregon), Asia Pacific (Mumbai), Asia Pacific (Sydney), Asia Pacific (Tokyo), Europe (Ireland), Europe (London), Europe (Stockholm) | No | The AWS Regions where you can create an app with a backend. | 
| Billing | Max overage limit (USD per month; managed in us-east-1, applies across all Regions) | 300 | No | Highest monthly overage cap that you can set for the account. Overage is available on Pro and Pro Plus. | 

Snippet taken from https://docs.aws.amazon.com/amplify/latest/userguide/multi-environments.html

```bash
aws amplifygen3 branch list --env preview
aws amplifygen3 branch get --name source-upload --env preview
```

For plan limits, such as monthly BCU-hours and storage per branch, see [Pricing and spend limits](https://docs.aws.amazon.com/amplify/latest/userguide/pricing.html). For the capacity ceiling of a branch’s database, see [Capacity](https://docs.aws.amazon.com/amplify/latest/userguide/backend-capacity.html).

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/quotas-chapter.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/quotas-chapter.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Snippet taken from https://docs.aws.amazon.com/amplify/latest/userguide/multi-environments.html: this page has no code; the snippet lists and inspects backend branches, which `Max branches per account` counts.
- Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/security_iam_backend.html (retrieved 2026-12-24): the condition for revoking a publishable key is added before the quota table, which names `publishable-key revoke`.
- Mechanical change: callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; the wording is unchanged.

## Related

- [README](./README.md)
- [Pricing and spend limits](./pricing.md)
- [Environments](../create-and-deploy-an-app/multi-environments.md)
- [Capacity](../amplify-backend/backend-capacity.md)
