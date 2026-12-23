---
source: https://docs.aws.amazon.com/amplify/latest/userguide/getting-started-next.html
---

# Tutorial: Deploy a Next.js app

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

This tutorial takes a few minutes, including setup. You deploy a Next.js app to the `preview` environment, connect a Git repository for continuous deploys, get pull request previews, and then deploy to `production`.

Amplify supports current Next.js versions. For the supported range, see [Next.js](https://docs.aws.amazon.com/amplify/latest/userguide/ssr-amplify-support.html).

> [!IMPORTANT]
> **Avoid charges**  
> The app can incur charges while it exists. For the plans and their prices, see [Pricing and spend limits](https://docs.aws.amazon.com/amplify/latest/userguide/pricing.html). To avoid charges, delete the app when you finish. For instructions, see [Clean up](https://docs.aws.amazon.com/amplify/latest/userguide/getting-started-next.html#getting-started-next-clean-up).

### Prerequisites

You need the following:
- The latest version of the AWS Command Line Interface (AWS CLI) v2, which includes the `aws amplifygen3` subcommand. To check, run `aws amplifygen3 help`. If the command isn’t found, install or update the AWS CLI by following [Installing or updating to the latest version of the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS CLI User Guide*.
- AWS credentials for your AWS account, and permissions for Amplify. To sign in, run `aws login`. It opens your browser and signs the AWS CLI in with your AWS Management Console credentials. If you use IAM Identity Center, run `aws sso login` instead. To check your credentials, run `aws sts get-caller-identity`. For more information, see [Getting started with the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-getting-started.html) in the *AWS CLI User Guide*. For the permissions, see [Give your account permissions](https://docs.aws.amazon.com/amplify/latest/userguide/security_iam_id-based-policy-examples.html#setup-permissions).
- Node.js 24 or later. We recommend the latest long-term support release. To check, run `node --version`.
- A repository on GitHub (github.com) or GitLab (gitlab.com), to connect your app to Git.

### Step 1: Set up your app

Create a Next.js app, and then initialize Amplify in it:

```bash
npx create-next-app@latest my-app
cd my-app
aws amplifygen3 local init
```

If you already have a Next.js app that builds successfully, use it instead, and run only `aws amplifygen3 local init` in its folder.

The `local init` command only creates files on your machine. Amplify doesn’t create anything in AWS until you deploy. The command names the app after the folder. To choose another name, add `--app` followed by the name.

You should see a new `amplify.jsonc` file in your app folder. In its `deploy` section, `install` is the command that installs your dependencies, `build` runs the Next.js adapter (`npx @aws-amplifygen3/adapter-nextjs`), and `output_directory` is the folder that Amplify deploys (`.amplify`). The adapter is the build command, so you don’t install an adapter package or change your `next.config` file. For more information, see [Configuration file](https://docs.aws.amazon.com/amplify/latest/userguide/build-settings-configuration.html).

Commit `amplify.jsonc` to your repository. The `local init` command adds `/.amplify/` to your `.gitignore` file, because that folder holds build output.

If you created a new app, replace its starter page before you deploy. The home page that `create-next-app` creates has a **Deploy Now** button for another hosting provider. Replace the contents of `app/page.tsx` with the following code, or with your own page. If you chose a `src` directory, the file is `src/app/page.tsx`.

```tsx
export default function Home() {
  return (
    <main>
      <h1>My app</h1>
      <p>Deployed with Amplify.</p>
    </main>
  )
}
```

> [!NOTE]
> This tutorial uses the `aws amplifygen3` commands. The `npm create amplify` and `npx ampx sandbox` commands are for Amplify Gen 2, not for AWS Amplify.

> [!NOTE]
> **Next.js 16.4 Partial Prerendering**  
> Current versions of `create-next-app` turn on Partial Prerendering with the `cacheComponents` and `partialPrefetching` options. Your app still deploys and works. Static pages stay static, but Partial Prerender pages render on the server for each request instead of serving a prerendered shell. To avoid this, scaffold with `--no-cache-components`, or remove those two options from your config if no code uses `use cache`.

### Step 2: Deploy to preview

Run the following command:

```bash
aws amplifygen3 deploy
```

The first deploy creates the app in your AWS account. The build runs in the cloud, from the `deploy` section of `amplify.jsonc`, so you don’t build the app locally. Amplify doesn’t upload your local `node_modules` folder. When the deploy finishes, open the preview URL to see your website.

On the first deploy to an environment, `Visit` shows `URL Pending` until the deployment finishes, and then the URL. The output looks like the following:

```text
$ aws amplifygen3 deploy
Deploying to App "my-app"
→ Uploading files
✓ Files uploaded in 2.4s

DeploymentID lq30ykfxm1 created in Environment preview!
  Visit:    URL Pending
  Monitor:  <console URL>
  → Queued...
  → In progress...
  ✓ Built in 41s
  ✓ Deployed in 12s
  ✓ Deployment succeeded! (58s)

  Visit:    https://preview-ab12--my-app-a1b2c3.amplify.app/
  Monitor:  <console URL>
```

If another app already has the name `my-app`, Amplify adds a random suffix, such as `-a1b2c3`, to the URL. Use the URL that the deploy prints.

### Step 3: Connect a Git repository

In this step, you connect a Git repository so that Amplify deploys your app automatically when you push.

Amplify connects repositories on github.com and gitlab.com only. It can’t connect a repository on another host, such as Bitbucket, AWS CodeCommit, GitHub Enterprise Server, or a self-managed GitLab. For such a repository, deploy your app with `aws amplifygen3 deploy` instead.

To connect your repository, push your app to a GitHub or GitLab repository first. Then run the following command. Replace {{https://github.com/my-org/my-app}} with the HTTPS URL of your repository.

```bash
aws amplifygen3 app edit --git https://github.com/my-org/my-app --git-branch main
```

After you connect the repository, the `production` environment tracks the `main` branch, and the `preview` environment tracks every other branch.

### Step 4: Use pull request previews

When you connect a repository, the `preview` environment already builds a preview for each pull request. Amplify builds a preview for a pull request when the `preview` environment tracks the pull request’s source branch. After Step 3, `preview` tracks every branch except `main`, so a pull request from a feature branch into `main` gets a preview.

Because `preview` also deploys every push to the branches it tracks, each commit on an open pull request deploys twice: once for the push and once for the pull request. To build each commit once, turn off push deploys for `preview`:

```bash
aws amplifygen3 env edit --deploy-on-push disable --env preview
```

By default, `preview` tracks every branch that `production` doesn’t track. To track specific branches instead, add `--git-branch` followed by a branch name or pattern.

### Step 5: Deploy to production

To deploy your app to production, run the following command. If you want to check your changes first, open your preview URL.

```bash
aws amplifygen3 deploy --env production
```

You should see your production URL, `https://my-app.amplify.app`. After you change your code, run `aws amplifygen3 deploy` again. The `deploy` command uses `preview` unless you add `--env production`. Because you connected a Git repository, a push to `main` also deploys to `production`.

### Clean up

Your app and both of its environments stay in your AWS account until you delete them.

> [!WARNING]
> **Deleting the app is permanent**  
> The following command deletes the app and both of its environments. You can’t undo this action.

Run the following command. Replace `my-app` with the name of your app.

```bash
aws amplifygen3 app delete --app my-app --yes
```

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/getting-started-next.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/getting-started-next.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; in-page links are written as absolute URLs of the source page; the wording is unchanged.
- Omitted: the Next steps link list at the end of the source page.

## Related

- [README](./README.md)
- [Next.js](../frameworks/ssr-amplify-support.md)
- [Frameworks](../frameworks/frameworks.md)
- [Tutorial: Deploy a website](./getting-started.md)
