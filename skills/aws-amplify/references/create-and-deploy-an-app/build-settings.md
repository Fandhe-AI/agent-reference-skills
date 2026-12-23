---
source: https://docs.aws.amazon.com/amplify/latest/userguide/build-settings.html
---

# Configure build settings

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

You update an app in the **Settings** tab of the Amplify console. Anyone with share access can update an app. If you’re using our new AWS experience, you can modify an app that’s not in your account. For more information, see [Invite team members](https://docs.aws.amazon.com/accounts/latest/reference/invite-team-members.html).

When you update an app, you can change the location of the source code, create new environment variables, or change which AWS role you’d like to use to control access to your app.

When you change any of the app settings, you need to redeploy your app. The Amplify console will direct you through the redeployment process.

### Update an app using the console

To change the location of the source code:

1. Sign in to the Amplify console.

1. Choose an app.

1. In the left navigation pane, choose **Settings**.

1. In **Build settings**, for **Source configuration**, choose **Edit**.

1. For **Code source**, select the new source.

1. For **Provider**, select your Git provider.

1. For **Connection**, choose your connection.

1. For **Build configuration**, do the following:
   - If you previously used a .zip file, you’ll need to provide some additional information. This is because Amplify will now build your code every time it redeploys, instead of redeploying the build assets you created locally.
     - For **Root directory**, enter the root directory. Use `./` if your app’s source code is at the repository root.
     - For **Install command**, enter the command to install your code. If you’re using node.js app, such as a React app, enter `npm ci`.
     - For **Build command**, enter the command to build your code. If you’re using node.js, such as a React app, use `npm run build`.
     - For **Output directory**, enter the directory where the output of your builds should be. If you don’t have a value you would use, enter `dist` 
   - If you are changing the Git provider, confirm the build configuration is correct.

1. For **Edit build settings**, choose **Save**.

If your app’s source is a .zip file and you want to upload a new .zip file, you do this by creating a new deployment. For more information, see [Deploy without Git](https://docs.aws.amazon.com/amplify/latest/userguide/manual-deploys.html).

### Update an app using the CLI:

The following CLI command updates the build command for an app:

```bash
aws amplifygen3 app edit --build-command "npm run build"
```

A `deploy.build` value in `amplify.jsonc` overrides this setting when you deploy.

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/build-settings.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/build-settings.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; the wording is unchanged.

## Related

- [README](./README.md)
- [Deploy without Git](./manual-deploys.md)
