# amplify-backend

| Name | Description | Path |
| --- | --- | --- |
| Amplify backend | An Amplify backend adds a PostgreSQL database, sign-up and sign-in for your app’s users, and a data API to your web app, and they work together from your first deployment. | [deploy-backend.md](./deploy-backend.md) |
| How the Amplify backend works | An Amplify backend has three parts: a database, auth, and a data API. | [backend-how-it-works.md](./backend-how-it-works.md) |
| Add or remove a backend | You can add an AWS Amplify backend to a new app or to an app that you already deployed, and you can remove the backend later. | [backend-add-remove.md](./backend-add-remove.md) |
| Database | Each Amplify backend includes a PostgreSQL database. | [backend-database.md](./backend-database.md) |
| Connect to your database | You can connect to your Amplify backend database in two ways: through the data API over HTTPS, or over a PostgreSQL connection. | [backend-database-connect.md](./backend-database-connect.md) |
| Tables and migrations | You create and change the tables in your Amplify backend database with migrations. | [backend-data.md](./backend-data.md) |
| Seed your database | To try your app with sample rows, such as demo notes or test products, seed a backend branch. | [backend-seed.md](./backend-seed.md) |
| Secure your data | Your website’s code contains the backend URL and the publishable key, so anyone who opens your site can call the Amplify backend data API with them. | [backend-rls.md](./backend-rls.md) |
| Extensions | An extension adds types, functions and operators to PostgreSQL, such as the `vector` type from pgvector. | [backend-extensions.md](./backend-extensions.md) |
| PostgreSQL differences | The Amplify backend database runs PostgreSQL 17, in deployed environments and on the local backend. | [backend-postgres.md](./backend-postgres.md) |
| Backups and restore | AWS Amplify keeps continuous automated backups of the PostgreSQL database in each backend branch of your Amplify backend. | [backend-backups.md](./backend-backups.md) |
| Capacity | The Amplify backend database runs on serverless PostgreSQL. | [backend-capacity.md](./backend-capacity.md) |
| Auth | Auth gives your app authentication, authorization, and user management, built into your Amplify backend. | [backend-auth.md](./backend-auth.md) |
| User sessions | Amplify backend auth creates a session when a user signs in. | [backend-auth-sessions.md](./backend-auth-sessions.md) |
| Server-side rendering | To read the signed-in user in route handlers and loaders, call `createServerAuth` from `@aws-amplifygen3/auth-js/server` with your publishable key. | [backend-auth-server-side.md](./backend-auth-server-side.md) |
| Email and password | Your users can create an account and sign in with an email address and a password. | [backend-auth-password.md](./backend-auth-password.md) |
| Social sign-in and OAuth | Amplify backend auth signs your users in with an account they already have at a provider. | [backend-auth-social.md](./backend-auth-social.md) |
| Passwordless sign-in | Your users can sign in without a password, with a link or a one-time code that Amplify backend auth emails to them. | [backend-auth-passwordless.md](./backend-auth-passwordless.md) |
| Passkeys | Your users can sign in with a passkey and confirm it with their device’s PIN, fingerprint or face. | [backend-auth-passkeys.md](./backend-auth-passkeys.md) |
| Two-step verification | A user who turns on two-step verification enters a second code after they sign in with a password, an email link or an email code. | [backend-auth-two-step.md](./backend-auth-two-step.md) |
| Managed sign-in page | Amplify backend auth can serve a managed sign-in page under `<backend URL>/auth/ui/`, with sign-in, sign-up and password reset. | [backend-auth-managed-sign-in.md](./backend-auth-managed-sign-in.md) |
| Auth configuration | The settings for Amplify backend auth are the `auth` object in the `backend` block of `amplify.jsonc`. | [backend-auth-config.md](./backend-auth-config.md) |
| Auth emails | The Amplify backend sends auth emails to your users, such as email verification links and password reset links. | [backend-auth-email.md](./backend-auth-email.md) |
| Manage users | Amplify backend auth stores your users in the `auth."user"` table. | [backend-users.md](./backend-users.md) |
| Data API | Each Amplify backend includes a data API, an HTTPS API that reads and writes the tables in your database and calls its database functions. | [backend-data-api.md](./backend-data-api.md) |
| Read data | Your AWS Amplify app reads the rows of your tables through the Amplify backend data API, with the client SDK or with HTTP requests. | [backend-data-api-query.md](./backend-data-api-query.md) |
| Write data | Your AWS Amplify app inserts, updates, upserts and deletes the rows of your tables through the Amplify backend data API, with the client SDK or with HTTP requests. | [backend-data-api-write.md](./backend-data-api-write.md) |
| Call the data API over HTTP | You can call the Amplify backend data API of your AWS Amplify app with HTTP requests from other languages and tools, such as Python, Go or `curl`. | [backend-data-api-http.md](./backend-data-api-http.md) |
| Call database functions | Your AWS Amplify app calls the functions in your `public` schema through the Amplify backend data API, with `rpc` from the client SDK or over HTTP. | [backend-data-api-rpc.md](./backend-data-api-rpc.md) |
| API keys and roles | Every request that your AWS Amplify app sends to the Amplify backend data API runs as one of three PostgreSQL roles: `anon`, `authenticated` or `service_role`. | [backend-keys.md](./backend-keys.md) |
| Generate TypeScript types | The AWS Amplify CLI writes a TypeScript `Database` type from the tables, views and functions in your Amplify backend database. | [backend-types.md](./backend-types.md) |
| Data API errors | When your AWS Amplify app calls the Amplify backend data API and the request fails, the client SDK returns an `error` object with a `code` and doesn’t throw. | [backend-data-api-errors.md](./backend-data-api-errors.md) |
| Develop locally | You can run your Amplify backend on your computer while you build your app. | [backend-local.md](./backend-local.md) |
| Local development workflow | Develop on your computer first, and deploy when the change works. | [backend-local-workflow.md](./backend-local-workflow.md) |
| Local database | The local backend runs a PostgreSQL database on your computer for your Amplify backend. | [backend-local-database.md](./backend-local-database.md) |
| Local console | The local console is a web page for your local AWS Amplify backend. | [backend-local-console.md](./backend-local-console.md) |
| Local auth and emails | The local AWS Amplify backend runs auth on your computer with the `backend.auth` settings in your `amplify.jsonc` file, the same settings that a deployment sends to an environment. | [backend-local-auth.md](./backend-local-auth.md) |
| Docker and Finch | `aws amplifygen3 local run` runs your local AWS Amplify backend in containers on your computer, with Docker or Finch. | [backend-local-runtimes.md](./backend-local-runtimes.md) |
| Server-side logic | Server-side logic is code that runs on a server, where your users can’t read or change it. | [backend-server-logic.md](./backend-server-logic.md) |
| Add server code to your app | Server code in your AWS Amplify app, such as a Next.js route handler, deploys with your app. | [backend-server-code.md](./backend-server-code.md) |
| Connect an AWS Lambda function | An AWS Lambda function calls the Amplify backend of your AWS Amplify app with the same backend client SDK as your app. | [backend-lambda.md](./backend-lambda.md) |
| Deploy functions with your app | Deploy one copy of each AWS Lambda function for each environment of your AWS Amplify app, such as `preview` and `production`. | [backend-lambda-deploy.md](./backend-lambda-deploy.md) |
| Run a function on a schedule | To run a job at a set rate, such as a nightly report or a cleanup of old rows, invoke an AWS Lambda function from Amazon EventBridge Scheduler. | [backend-lambda-schedule.md](./backend-lambda-schedule.md) |
