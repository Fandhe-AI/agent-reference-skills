# create-and-deploy-an-app

| Name | Description | Path |
| --- | --- | --- |
| Create and deploy an app | In this section, you’ll learn how to create the fundamental unit of Amplify, an app. | [deploy-your-app-app.md](./deploy-your-app-app.md) |
| Deploy without Git | You can deploy an app without connecting a Git repository. | [manual-deploys.md](./manual-deploys.md) |
| Delete your app | With AWS Amplify, you can delete your app at any time. | [deploy-your-app-delete-app.md](./deploy-your-app-delete-app.md) |
| Configuration file | In this section, you’ll learn what the `amplify.jsonc` file is, and how to use it to build your Amplify apps. | [build-settings-configuration.md](./build-settings-configuration.md) |
| Configure build settings | You update an app in the **Settings** tab of the Amplify console. | [build-settings.md](./build-settings.md) |
| View your build logs | As your app deploys, you can view the build logs. | [deploy-your-app-build-logs.md](./deploy-your-app-build-logs.md) |
| Use environments for your apps | Learn what environments are and how to use preview, production, and custom pre-production environments. | [multi-environments.md](./multi-environments.md) |
| Create a custom environment | In addition to the production and preview environments, you can create your own pre-production environments. | [deploy-your-app-create-environment.md](./deploy-your-app-create-environment.md) |
| Create a new deployment | You can create a new deployment at any time using the Amplify console or CLI. | [deploy-your-app-deployments.md](./deploy-your-app-deployments.md) |
| Promote a deployment | By default, when you create a deployment, the deployment is automatically set as the environment URL. | [deploy-your-app-promote.md](./deploy-your-app-promote.md) |
| Gradual deployments | A gradual deployment ramps traffic to a new deployment in stages so you can watch for problems before it serves everyone. | [deploy-your-app-gradual-deployments.md](./deploy-your-app-gradual-deployments.md) |
| Determine which deployment is serving traffic | Each environment has a stable environment URL that always points to the currently active deployment. | [deploy-your-app-serving-traffic.md](./deploy-your-app-serving-traffic.md) |
| Skew protection | When you deploy a new version of your AWS Amplify app, visitors who already have a page open still run the code of the earlier deployment. | [skew-protection.md](./skew-protection.md) |
| Create an instant rollback | An instant rollback moves an environment URL, with no rebuild, to the newest successful deployment that was created before the one it serves now. | [instant-rollback.md](./instant-rollback.md) |
| Set up continuous deployment from Git | With continuous deployment, AWS Amplify builds and deploys your app when you push to your Git repository or open a pull request. | [continuous-deployment.md](./continuous-deployment.md) |
| Pull requests for your Amplify app | If your app code is stored in GitHub or GitLab, Amplify supports advanced pull request settings. | [pr-previews.md](./pr-previews.md) |
| Deploy with GitHub Actions | GitHub Actions is the built-in continuous integration and continuous delivery (CI/CD) platform for GitHub. | [build-with-amplifygen3-github-actions.md](./build-with-amplifygen3-github-actions.md) |
| Deploy with an Amplify Gen 2 backend | Amplify Gen 2 defines your backend (authentication, data, and storage) in TypeScript with the Amplify backend tooling (`ampx`). | [build-with-amplifygen3-amplify-gen2-backend.md](./build-with-amplifygen3-amplify-gen2-backend.md) |
