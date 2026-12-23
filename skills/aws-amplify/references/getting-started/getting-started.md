---
source: https://docs.aws.amazon.com/amplify/latest/userguide/getting-started.html
---

# Tutorial: Deploy a website

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

This tutorial takes a few minutes, including setup. You create an app in your AWS account, deploy it to `preview`, and then deploy it to `production`.

> [!IMPORTANT]
> **Avoid charges**  
> The app can incur charges while it exists. For the plans and their prices, see [Pricing and spend limits](https://docs.aws.amazon.com/amplify/latest/userguide/pricing.html). To avoid charges, delete the app when you finish. For instructions, see [Clean up](https://docs.aws.amazon.com/amplify/latest/userguide/getting-started.html#quickstart-clean-up).

### Prerequisites

You need the following:
- The latest version of the AWS Command Line Interface (AWS CLI) v2, which includes the `aws amplifygen3` subcommand. To check, run `aws amplifygen3 help`. If the command isn’t found, install or update the AWS CLI by following [Installing or updating to the latest version of the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS CLI User Guide*.
- AWS credentials for your AWS account, and permissions for Amplify. To sign in, run `aws login`. It opens your browser and signs the AWS CLI in with your AWS Management Console credentials. If you use IAM Identity Center, run `aws sso login` instead. To check your credentials, run `aws sts get-caller-identity`. For more information, see [Getting started with the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-getting-started.html) in the *AWS CLI User Guide*. For the permissions, see [Give your account permissions](https://docs.aws.amazon.com/amplify/latest/userguide/security_iam_id-based-policy-examples.html#setup-permissions).
- Node.js 24 or later. We recommend the latest long-term support release. To check, run `node --version`.

> [!TIP]
> **Secure your AWS account first**  
> If your account is new, secure the root user with multi-factor authentication (MFA), and use an administrative IAM user or role instead of the root user for daily work.

### Step 1: Set up your app

Create a Next.js app, and then initialize Amplify in it:

```bash
npx create-next-app@latest my-app
cd my-app
aws amplifygen3 local init
```

To use another framework that Amplify detects, such as React with Vite, Vue, or Angular, use your own app instead of the Next.js app. `aws amplifygen3 local init` detects the framework and fills in its build settings. For the list of frameworks, see [Frameworks](https://docs.aws.amazon.com/amplify/latest/userguide/frameworks.html).

The `local init` command only creates files on your machine. Amplify doesn’t create anything in AWS until you deploy. The command names the app after the folder. To choose another name, add `--app` followed by the name.

You should see a new `amplify.jsonc` file in your app folder. The file’s `deploy` section tells Amplify how to build your website. For more information, see [Configuration file](https://docs.aws.amazon.com/amplify/latest/userguide/build-settings-configuration.html).

If you created the Next.js app, replace its starter page before you deploy. The home page that `create-next-app` creates has a **Deploy Now** button for another hosting provider. Replace the contents of `app/page.tsx` with the following code, or with your own page. If you chose a `src` directory, the file is `src/app/page.tsx`.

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

### Step 2: Deploy to preview

Run the following command:

```bash
aws amplifygen3 deploy
```

The first deploy creates the app in your AWS account. The build runs in the cloud, from the `deploy` section of `amplify.jsonc`. Amplify doesn’t upload your local `node_modules` folder. When the deploy finishes, you should see your preview URL, such as `https://preview-xxxx--my-app.amplify.app`, where `xxxx` is the preview ID that Amplify assigns. Open the URL to see your website.

For Nuxt, Astro, and SvelteKit, `deploy` offers to install the framework adapter that the build needs. For the setup, see the page for your framework in [Frameworks](https://docs.aws.amazon.com/amplify/latest/userguide/frameworks.html).

### Step 3: Deploy to production

To deploy your app to production, run the following command. If you want to check your changes first, open your preview URL.

```bash
aws amplifygen3 deploy --env production
```

You should see your production URL, such as `https://my-app.amplify.app`. If another app already has the name, Amplify adds a random suffix, so use the URL from the deploy output. After you change your code, run `aws amplifygen3 deploy` again. The `deploy` command uses `preview` unless you add `--env production`.

### Clean up

Your app and both of its environments stay in your AWS account until you delete them.

> [!WARNING]
> **Deleting the app is permanent**  
> The following command deletes the app and both of its environments. You can’t undo this action.

Run the following command. Replace `my-app` with the name of your app.

```bash
aws amplifygen3 app delete --app my-app --yes
```

The `app delete` command doesn’t delete integrations. To delete one, run `aws amplifygen3 integration delete --name integration-name`.

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/getting-started.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/getting-started.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; in-page links are written as absolute URLs of the source page; the wording is unchanged.
- Omitted: the Next steps link list at the end of the source page.

## Related

- [README](./README.md)
- [Tutorial: Deploy a Next.js app](./getting-started-next.md)
- [Tutorial: Create a full-stack app](./getting-started-tutorial-fullstack.md)
- [Frameworks](../frameworks/frameworks.md)
- [Deploy with AI coding agents](./deploy-with-ai-agents.md)
