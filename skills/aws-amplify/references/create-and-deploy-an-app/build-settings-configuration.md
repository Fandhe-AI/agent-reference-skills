---
source: https://docs.aws.amazon.com/amplify/latest/userguide/build-settings-configuration.html
---

# Configuration file

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

In this section, you’ll learn what the `amplify.jsonc` file is, and how to use it to build your Amplify apps.

### What is the `amplify.jsonc` file?

 AWS Amplify reads your app’s build, backend and routing settings from the `amplify.jsonc` file. Use the file to set your install and build commands, define a backend database and authentication, and add redirect and rewrite rules. You keep it in version control with your source code. It’s optional, but create one when you develop your app.

### Create the configuration file

To create the configuration file, first create a new app with a framework.

Then in your app directory, use the following command to initialize Amplify:

```bash
aws amplifygen3 create
```

The command detects what framework you’re using and automatically configures the `amplify.jsonc`:

```jsonc
{
  "name": "my-app",
  "deploy": {
    "install": "npm ci",
    "build": "npx @aws-amplifygen3/adapter-nextjs",
    "output_directory": ".amplify",
  },
}
```

In this example, Amplify detected that the command was run inside a Next.js project directory.

Later commands also write the file. For example, `aws amplifygen3 local init` and `aws amplifygen3 deploy` add or update settings in it.

### Handling environments in your configuration file

Environments are different deployment locations for your Amplify app. Amplify uses the `env` key to separate environment-specific settings. For more information, see [Environments](https://docs.aws.amazon.com/amplify/latest/userguide/multi-environments.html).

```jsonc
{
  "name": "my-app",
  "deploy": {
    "install": "npm ci",
    "build": "npm run build",
    "output_directory": ".amplify",
  },
  "env": {
    "preview": {},
    "production": {},
  },
}
```

Integrations are not managed in the `amplify.jsonc` file. To connect integrations to your environments, use `aws amplifygen3 integration connect`. For more information, see [Integrations](https://docs.aws.amazon.com/amplify/latest/userguide/integrations.html).

Environment variables are not managed in the `amplify.jsonc` file. Manage your environment variables using the CLI or Amplify console. For details on managing environment variables, see the [CLI Reference](https://docs.aws.amazon.com/amplify/latest/userguide/aws-cli-support-chapter.html).

For reference information on the amplify.jsonc file, see the [amplify.jsonc file reference](https://docs.aws.amazon.com/amplify/latest/userguide/yml-specification-syntax.html).

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/build-settings-configuration.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/build-settings-configuration.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; the wording is unchanged.

## Related

- [README](./README.md)
- [Use environments for your apps](./multi-environments.md)
