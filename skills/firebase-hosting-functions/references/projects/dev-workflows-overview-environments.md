---
source: https://firebase.google.com/docs/projects/dev-workflows/overview-environments
---

# Environments in a development workflow

Use a **separate Firebase project for each environment**, and at least one pre-production environment that is isolated from production data.

## Signature / Usage

Give each project an alias in the project directory, and deploy to the alias that you name:

Snippet taken from https://firebase.google.com/docs/cli

```bash
firebase use --add
```

Adapted (not in the official docs): a deployment to a project alias named `staging`.

```bash
firebase deploy --project staging
```

Name the project in each deployment. Then the target does not depend on the alias that is currently active.

## Options / Props

| Environment | Purpose | Data |
| --- | --- | --- |
| Development | Isolated place for each developer, ideally local | Similar to production, but **never data of real users**. Include data that caused bugs |
| Test and QA | Automated tests, manual tests of release candidates | Representative data and corner cases; reset for each test run |
| Staging | Copy of the production infrastructure, possibly without integrations with side effects, such as sending email | Realistic, but fake or anonymized |
| Production | One for each application | Real data of your users |

## Notes

- A *deployment pipeline* moves a feature or a release through the environments to production.
- Tag the production project as a ["production" environment type](https://firebase.google.com/support/faq#set-environment-type) in the Firebase console. The tag is a reminder for your team.
- Do not set up Analytics in most pre-production environments, so that tests do not change production analytics.
- For local development, the [Local Emulator Suite](../emulator-suite/overview.md) needs no cloud resources.
- Source: https://firebase.google.com/docs/projects/dev-workflows/overview-environments (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [General best practices for projects](./dev-workflows-general-best-practices.md)
- [General security guidelines](./dev-workflows-general-security-guidelines.md)
- [Multiple projects in one app](./multiprojects.md)
- [App Hosting with multiple environments](../app-hosting/multiple-environments.md)
