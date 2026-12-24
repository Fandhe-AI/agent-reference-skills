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
