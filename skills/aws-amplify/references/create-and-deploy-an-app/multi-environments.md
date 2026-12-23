---
source: https://docs.aws.amazon.com/amplify/latest/userguide/multi-environments.html
---

# Use environments for your apps

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

Learn what environments are and how to use preview, production, and custom pre-production environments.

### What is an environment?

Environments are isolated deployment locations. Use environments to safely test your changes in a preview environment before releasing your app to a production environment that you share with others. Amplify supports *production* and *preview* environments by default, and you can create additional pre-production environments for your workflows. These environments have their own AWS resources, configuration, and app URL.

An environment has its own:
- AWS permissions and service access
- Environment variables, secrets, and settings
- Domains and subdomains
- AWS resources integrated with your app
- Deployment tracking
- Deployment history
- Backend data, in branches that each have their own database and sign-in users, if your app has a backend

### Preview environment

The preview environment is for development and testing. If you upload your app using GitHub or GitLab, by default, every time you push a change to a non-main branch, Amplify automatically builds and deploys to the preview environment and gives you a live URL to test your changes.

Each environment has a stable URL, and each deployment has its own URL. Both are on `amplify.app`, and Amplify assigns the label in front of the app name. The preview environment’s URL looks like the following:

 `https://preview-ab12--<app-name>.amplify.app` 

To find the URL of an environment, read it from the output of `aws amplifygen3 deploy` or `aws amplifygen3 env get`.

You can use Amazon Route 53 to use your own domain name for the preview URL. For more information, see [Custom domains](https://docs.aws.amazon.com/amplify/latest/userguide/custom-domains.html).

### Production environment

The production environment is where you deploy your live app. End users access your production environment to experience your app. If you upload your app using GitHub or GitLab, by default, Amplify only builds and deploys when you push a change to the `main` branch.

The Git source is `main`, but you can change this value. The URL for your production environment never changes, it’s always the following:

 `https://<app-name>.amplify.app` 

You can use Amazon Route 53 to use your own domain name for the production URL. For more information, see [Custom domains](https://docs.aws.amazon.com/amplify/latest/userguide/custom-domains.html).

### Custom environments

In addition to the production and preview environments, you can create your own pre-production environments. The production and preview environments are created automatically and can’t be removed, but custom environments let you add stages like staging or QA to your workflow.

When you create a custom environment, you choose a name and can optionally turn on branch tracking. When branch tracking is enabled, any merge or update to the tracked branch automatically generates a deployment to that environment.

### Backend data in environments

If your app has a backend, each environment keeps its backend data in branches. A branch is its own database, with its own sign-in users, publishable key, and backend URL, so a user who signs up in one branch can’t sign in to another. Each deployment gives your app its branch’s URL as `AMPLIFY_BACKEND_URL`, so deployments that use different branches call different databases.

#### Which branch a deployment uses

| Deployment | Branch it uses | 
| --- | --- | 
| Any deployment to `production`  |  `production`  | 
| An `aws amplifygen3 deploy` from the CLI to another environment |  `source-upload`, which every CLI deployment to that environment shares | 
| A deployment from a push to a Git branch, in another environment | A branch named after the Git branch | 
| A pull request’s deployment, in another environment | The branch of the pull request’s source Git branch, which pushes to that Git branch also use | 

An app with a backend never deploys a pull request from a fork.

A deployment creates its branch the first time it needs one, and the new branch starts empty. That first deployment applies your migrations and the sign-in settings in `amplify.jsonc`. No rows or users come from another branch or environment, so put the reference data that every branch needs in a migration. For migrations, see [Tables and migrations](https://docs.aws.amazon.com/amplify/latest/userguide/backend-data.html), and for sample data, see [Seed your database](https://docs.aws.amazon.com/amplify/latest/userguide/backend-seed.html).

No command creates a branch for your deployments to use. Without Git, every CLI deployment to an environment other than `production` uses `source-upload`, so the migrations of two developers meet in one database. To give each developer a database of their own, create an environment for each one. The following commands create an environment named `dev-alex` and deploy to it:

```bash
aws amplifygen3 env create --name dev-alex
aws amplifygen3 deploy --env dev-alex
```

On the free plan, an app that has `preview` and `production` already has as many environments as the plan allows. There, `aws amplifygen3 env create` refuses another one with `You’ve reached the maximum number of environments for this app.` Upgrade your plan first.

#### List, inspect, and delete branches

```bash
aws amplifygen3 branch list --env preview
aws amplifygen3 branch get --name source-upload --env preview
```

 `aws amplifygen3 branch get` shows the branch’s ARN, Git branch, backend URL, and status, which is `READY` when the branch serves requests. It also shows the branch’s backend capacity unit hours (BCU-hours) this month, its storage, and its connections. A branch with a long ID and `-` in place of a Git branch can hold the environment’s earlier data, although no deployment uses it.

A branch keeps running until you delete it or the backend is paused, and each branch counts against your account’s branch limit. `aws amplifygen3 branch list --all` lists every branch in the account with its app and environment. For the limit, see [Quotas](https://docs.aws.amazon.com/amplify/latest/userguide/quotas-chapter.html). For when Amplify pauses a backend, see [Capacity](https://docs.aws.amazon.com/amplify/latest/userguide/backend-capacity.html).

> [!WARNING]
> **Deleting a branch is permanent**  
> `aws amplifygen3 branch delete` deletes the branch and its data for good. Check what a branch holds before you delete it.

```bash
aws amplifygen3 branch delete --name feature-login --env preview
```

The command refuses `production`. For another branch it asks you to confirm, and then it refuses the branch that the environment’s live deployment uses unless you add `--allow-deployed-branch`. `--yes` skips the prompt, not that check. If the command can’t read which deployment is live, it warns and deletes the branch. If a later deployment needs the deleted branch, such as a CLI deployment for `source-upload` or a push for a Git branch’s branch, it creates the branch again with an empty database. Closing or merging a pull request, or deleting a Git branch, leaves the backend branch and its data in place. `aws amplifygen3 env delete` deletes an environment’s branches with it. To delete every branch, see [Add or remove a backend](https://docs.aws.amazon.com/amplify/latest/userguide/backend-add-remove.html).

#### Deploy against another branch

To run one CLI deployment against another branch of the same environment, such as the branch that a Git branch’s pushes use, add `--branch-arn` with the ARN that `aws amplifygen3 branch get` shows:

```bash
aws amplifygen3 deploy --env preview --branch-arn <branch-arn>
```

The branch must already exist. A deployment with this flag never creates one, and it stops before it uploads anything when the branch is missing. The next deployment without the flag goes back to `source-upload`. In `production`, the flag accepts only the `production` branch, and you can’t combine it with `--allow-destroy`. `aws amplifygen3 deployment get --id <deployment-id>` shows the branch that a deployment ran against.

#### Backend settings for each environment

Each deployment applies the backend settings of its environment:

| Setting | In `amplify.jsonc`  | With the CLI | For more information | 
| --- | --- | --- | --- | 
| Capacity ceiling, from 1 to 256 BCUs |  `backend.database.maxBackendCapacityUnits`  |  `aws amplifygen3 env edit --max-backend-capacity-units`  |  [Capacity](https://docs.aws.amazon.com/amplify/latest/userguide/backend-capacity.html)  | 
| Backup retention, from 1 to 35 days |  `backend.database.backupRetentionDays`  |  `aws amplifygen3 env edit --backup-retention-days`  |  [Backups and restore](https://docs.aws.amazon.com/amplify/latest/userguide/backend-backups.html)  | 
| Sign-in settings |  `backend.auth`  |  `aws amplifygen3 env edit --auth-config`  |  [Auth configuration](https://docs.aws.amazon.com/amplify/latest/userguide/backend-auth-config.html)  | 

In `amplify.jsonc`, the root `backend` block applies to every environment, and an `env.<env>.backend` block applies to one. For each database setting, a deployment uses the environment’s own block first, then the root block, then the value that `aws amplifygen3 env edit` stored. Your plan can allow less than these ranges. A deployment uses sign-in settings stored with `--auth-config` only when `amplify.jsonc` has no `backend.auth`.

 `aws amplifygen3 env create` takes the same database flags. To see the values that an environment has applied and the values it has stored, run `aws amplifygen3 env get --env production`.

### Environment permissions

Each environment uses an IAM role to access the AWS resources it needs at build and runtime. When you create an environment, Amplify can create this role for you, or you can choose an existing role of your own.

By default, Amplify creates a role that uses the minimum permissions that your connected integrations require. You can modify the role to allow full permissions, or choose a different role, at any time. We recommend that you don’t allow full permissions.

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/multi-environments.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/multi-environments.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; the wording is unchanged.
- Omitted: the **Next steps** link list at the end of the source page.

## Related

- [README](./README.md)
- [Use a custom domain for your environment](../customize-your-app/custom-domains.md)
