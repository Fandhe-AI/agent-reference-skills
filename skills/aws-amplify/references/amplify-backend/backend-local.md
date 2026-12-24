---
source: https://docs.aws.amazon.com/amplify/latest/userguide/backend-local.html
---

# Develop locally

## Signature / Usage

You can run your Amplify backend on your computer while you build your app. The local backend runs a PostgreSQL database, auth and a data API in Docker or Finch. When your app works, run `aws amplifygen3 deploy` from the AWS Amplify CLI to deploy it to AWS, where other people can use it.

### Why develop locally

Developing on your computer has the following advantages:
- **Works without an AWS account** – The local commands need no AWS account or AWS credentials, and they create no resources in AWS.
- **Nothing to pay while you build** – The local backend runs on your computer, so it adds no charges to your AWS bill.
- **A change loop on your computer** – You apply a migration, try it in your app and reset your data as often as you need, with no deployment in between. An AI coding agent can run the same loop on its own, many times in a row.
- **Data that stays on your computer** – Your local data and local users are separate from every environment, such as `preview` and `production`.
- **Offline work** – After the first download, the local backend starts without a network connection for up to 7 days.
- **The same migrations and auth settings** – The local backend applies the same migrations and auth settings as a deployment.

### Quickstart

Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/backend-local-workflow.html

> [!IMPORTANT]
> Pass `--type fullstack` each time you run `local init` in a project with a backend. Without it, the command comments out the `backend` block. `local init` and `local backend add` rewrite `amplify.jsonc` with only `name`, `env`, `deploy`, and `backend`. They drop your comments and every other top-level key, such as `routes`, `cache_key`, and `spa_fallback`, without a warning, so save a copy of the file first. With `--force`, the command rewrites `amplify.jsonc` and `amplify.local.json`, and you lose your edits to both, including `backend.auth`. The app name resets to the `--app` value or the folder name.

Follow these steps to start a local backend for your app:

1. Start Docker or Finch.

1. In your app’s folder, run the following command to add a backend:

   ```bash
   aws amplifygen3 local init --type fullstack
   ```

   If your app already has an `amplify.jsonc` file, run `aws amplifygen3 local backend add` instead.

1. Install your app’s dependencies, such as with `npm install`.

1. Run the following command to start the local backend and your app’s dev server:

   ```bash
   aws amplifygen3 local run
   ```

   You should see the backend URL, your app’s address, and the addresses of the local console and Mailpit.

1. When you’re done, run `aws amplifygen3 local stop`. Your local data stays for the next run.

### Work locally

Use the following pages to work with the local backend:
- **[Local development workflow](https://docs.aws.amazon.com/amplify/latest/userguide/backend-local-workflow.html)** – Start a new app or work on an existing one, make a change, and deploy it to `preview`.
- **[Local database](https://docs.aws.amazon.com/amplify/latest/userguide/backend-local-database.html)** – Apply migrations, run SQL, load seed data, reset the local database and test your row-level security (RLS) policies.
- **[Local console](https://docs.aws.amazon.com/amplify/latest/userguide/backend-local-console.html)** – Browse your tables, run SQL, create test users and read logs in your browser.
- **[Local auth and emails](https://docs.aws.amazon.com/amplify/latest/userguide/backend-local-auth.html)** – Sign in as local users, call the data API with the local publishable key, and read auth emails in Mailpit.
- **[Docker and Finch](https://docs.aws.amazon.com/amplify/latest/userguide/backend-local-runtimes.html)** – Choose the container runtime, and pick the PostgreSQL client that the `db` commands use.

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/backend-local.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/backend-local.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/backend-local-workflow.html (retrieved 2026-12-24): the note that `local init` and `local backend add` rewrite `amplify.jsonc` is added before the steps that run them.
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; spaces just inside emphasis markers (`** text **`) are removed; links, including in-page links, are written as absolute URLs of the official pages; the wording is unchanged.

## Related

- [README](./README.md)
- [Local development workflow](./backend-local-workflow.md)
- [Local database](./backend-local-database.md)
- [Local console](./backend-local-console.md)
- [Local auth and emails](./backend-local-auth.md)
- [Docker and Finch](./backend-local-runtimes.md)
