---
source: https://docs.aws.amazon.com/amplify/latest/userguide/backend-database.html
---

# Database

## Signature / Usage

Each Amplify backend includes a PostgreSQL database. You can connect your applications to the database with the [Data API](https://docs.aws.amazon.com/amplify/latest/userguide/backend-data-api.html), or with PostgreSQL clients and tools such as `psql`, Drizzle, and Prisma. AWS Amplify creates the database with your backend and runs it, and each deployment applies the schema and access rules in your repository.

The database is serverless. You don’t choose instance sizes, and you don’t pay for compute while no one is using your app. The database wakes in seconds when users arrive, and scales to handle more of them as your app grows, with no migration to a larger database.

By default, each app has two environments, `production` and `preview`, and each environment has its own backend branch. Each environment that you add, and each Git branch that you push, also gets its own backend branch.

Backend branches are isolated from each other. Each backend branch has its own database, auth, schema, publishable key and backend URL. Test users that you create in `preview` can’t sign in to `production`. A new backend branch starts with your schema and no rows or users, and deployments never copy data between backend branches. To test with sample data, seed a backend branch with the Amplify CLI after a deployment. For more information, see [Seed your database](https://docs.aws.amazon.com/amplify/latest/userguide/backend-seed.html).

Snippet taken from https://docs.aws.amazon.com/amplify/latest/userguide/backend-database-connect.html

```bash
aws amplifygen3 db query "select count(*) from public.notes" --env production
```

### About the database

The database has the following characteristics:
- **Serverless** – The database scales up and down with your app’s load, up to the maximum capacity that you set for each environment.
- **Sleeps when idle** – When your app has no traffic, the backend goes to sleep, and the next request wakes it in seconds. You’re not charged for compute while it’s asleep. For more information about capacity and idle behavior, see [Capacity](https://docs.aws.amazon.com/amplify/latest/userguide/backend-capacity.html).
- **Usage** – Amplify counts storage whether or not your app has traffic. For more information about backend pricing, see [Pricing and spend limits](https://docs.aws.amazon.com/amplify/latest/userguide/pricing.html).
- **A backend branch for each Git branch** – Each Git branch that you push gets its own backend branch. Merging the Git branch doesn’t delete it.

  Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/multi-environments.html

  > **Deleting a branch is permanent**  
  > `aws amplifygen3 branch delete` deletes the branch and its data for good. Check what a branch holds before you delete it.

  To delete one, run `aws amplifygen3 branch delete`.
- **Point-in-time restore** – Amplify keeps backups for the retention period that you set for each environment. You can restore `production` to any time in that window. Amplify restores the data into a new backend branch.
- **Extensions** – You can turn on the PostgreSQL extensions that Amplify allows, such as pgvector and PostGIS.
- **Local development** – To run the database on your computer, see [Develop locally](https://docs.aws.amazon.com/amplify/latest/userguide/backend-local.html).

### Work with the database

Use the following pages to work with the database:
- **[Connect to your database](https://docs.aws.amazon.com/amplify/latest/userguide/backend-database-connect.html)** – Run SQL, and connect `psql`, other PostgreSQL clients and server code with your AWS credentials.
- **[Tables and migrations](https://docs.aws.amazon.com/amplify/latest/userguide/backend-data.html)** – Create and change tables with SQL migrations. Each deployment applies them to the environment’s backend branch.
- **[Seed your database](https://docs.aws.amazon.com/amplify/latest/userguide/backend-seed.html)** – Load sample data into a deployed environment from a seed file.
- **[Secure your data](https://docs.aws.amazon.com/amplify/latest/userguide/backend-rls.html)** – Grant access to your tables, and write row-level security (RLS) policies for the rows that each user can read and change.
- **[Extensions](https://docs.aws.amazon.com/amplify/latest/userguide/backend-extensions.html)** – Turn on the PostgreSQL extensions that Amplify allows, such as pgvector and PostGIS.
- **[PostgreSQL differences](https://docs.aws.amazon.com/amplify/latest/userguide/backend-postgres.html)** – See what differs from a PostgreSQL server that you run yourself.
- **[Backups and restore](https://docs.aws.amazon.com/amplify/latest/userguide/backend-backups.html)** – Set how long Amplify keeps backups, and restore `production` to a point in time.
- **[Capacity](https://docs.aws.amazon.com/amplify/latest/userguide/backend-capacity.html)** – Set the maximum capacity for each environment, and see how the database scales.

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/backend-database.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/backend-database.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Snippet taken from https://docs.aws.amazon.com/amplify/latest/userguide/backend-database-connect.html (retrieved 2026-12-24): the source page has no code, so the `aws amplifygen3 db query` command is borrowed: this page says that you can connect to the database with PostgreSQL clients and tools, and the command runs SQL on it.
- Text taken from https://docs.aws.amazon.com/amplify/latest/userguide/multi-environments.html (retrieved 2026-12-24): the warning that deleting a branch is permanent is added before the `branch delete` command.
- Mechanical change (MD037): spaces just inside emphasis markers (`** text **`) were removed; the wording is unchanged.
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; links are written as absolute URLs of the official pages; the wording is unchanged.

## Related

- [README](./README.md)
- [Seed your database](./backend-seed.md)
- [Capacity](./backend-capacity.md)
- [Connect to your database](./backend-database-connect.md)
- [Tables and migrations](./backend-data.md)
- [Secure your data](./backend-rls.md)
- [Extensions](./backend-extensions.md)
- [PostgreSQL differences](./backend-postgres.md)
- [Backups and restore](./backend-backups.md)
