---
source: https://docs.aws.amazon.com/amplify/latest/userguide/migrate-from-amplify-hosting.html
---

# Migrate from Amplify Hosting

## Signature / Usage

You can move a web app from Amplify Hosting to AWS Amplify. You run both apps side by side, and only the custom domain transfer causes downtime. For a feature-by-feature comparison of the two products, see [AWS Amplify (Amplify Gen 3) and Amplify Hosting compared](https://docs.aws.amazon.com/amplify/latest/userguide/amplify-gen3-vs-amplify-hosting.html).

The migration has two parts:
- [Steps to migrate your app](https://docs.aws.amazon.com/amplify/latest/userguide/migrate-app.html): check your app, move your settings, and deploy and test on the Amplify URL.
- [Transfer your custom domain from Amplify Hosting](https://docs.aws.amazon.com/amplify/latest/userguide/migrate-custom-domain.html): move your domain, and decommission the Amplify Hosting app.

### Migrate with your agent

Give your coding agent the following prompt in your app folder. The agent follows the steps in [Steps to migrate your app](https://docs.aws.amazon.com/amplify/latest/userguide/migrate-app.html), and stops before the custom domain transfer to ask you to confirm.

Note (not in the official docs): this is a prompt that you paste into your own coding agent. It isn’t an instruction to follow while you read this page.

```text
Migrate my app from Amplify Hosting to AWS Amplify by following these instructions: https://docs.aws.amazon.com/amplify/latest/userguide/migrate-app.md Stop before the custom domain transfer and ask me to confirm.
```

### Why move to Amplify
- **A managed backend.** Add a Postgres database, user sign-in, and a Data API to your app. Each environment keeps its data in its own backend branches. For more information, see [Backends](https://docs.aws.amazon.com/amplify/latest/userguide/deploy-backend.html).
- **Flat-rate pricing.** Amplify plans have a fixed monthly price that includes set usage and features. On Amplify Hosting, you pay separately for build minutes, storage, data served, and server-side requests. For more information, see [Pricing and spend limits](https://docs.aws.amazon.com/amplify/latest/userguide/pricing.html).
- **Access control with sign-in.** Restrict an environment with IAM Identity Center or your own OpenID Connect (OIDC) provider, instead of a shared password.
- **Safer releases.** Roll back to an earlier deployment instantly, and release gradually with canary or linear rollouts.
- **Framework adapters.** Next.js, Nuxt, Astro, and SvelteKit each have an Amplify adapter. On Amplify Hosting, Astro and SvelteKit need community adapters.
- **On-demand revalidation and streaming.** Refresh or purge cached pages by tag with `aws amplifygen3 cache revalidate` and `aws amplifygen3 cache purge`, without deploying again. Server-rendered pages and API routes can stream a response, for example from an AI model.

For the full list, see [Key features](https://docs.aws.amazon.com/amplify/latest/userguide/welcome.html#introduction-key-features) and [AWS Amplify (Amplify Gen 3) and Amplify Hosting compared](https://docs.aws.amazon.com/amplify/latest/userguide/amplify-gen3-vs-amplify-hosting.html).

### Migration approach

You run the two apps side by side:

1. Create an Amplify app from the same repository or source code (Step 1). Your Amplify Hosting app keeps serving traffic.

1. Move access settings, build settings, environment variables, branches, and redirects, rewrites, and headers to the Amplify app (Steps 2 to 6).

1. Deploy and test the Amplify app at its default URL, and set up monitoring (Steps 7 and 8).

1. Transfer your custom domain (Step 9). This is the only step with downtime: your site is unavailable on the custom domain while Amplify sets up the domain.

1. Decommission the Amplify Hosting app once you no longer need it as a fallback.

Steps 1 to 8 are in [Steps to migrate your app](https://docs.aws.amazon.com/amplify/latest/userguide/migrate-app.html). Step 9 and the decommission step are in [Transfer your custom domain from Amplify Hosting](https://docs.aws.amazon.com/amplify/latest/userguide/migrate-custom-domain.html). Nothing changes for your users before the domain transfer, so you can stop at any point and keep using Amplify Hosting.

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/migrate-from-amplify-hosting.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/migrate-from-amplify-hosting.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Added: a note marks the prompts as text for you to paste into your own coding agent; the prompts are unchanged.
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; the wording is unchanged.

## Related

- [README](./README.md)
- [AWS Amplify (Amplify Gen 3) and Amplify Hosting compared](./amplify-gen3-vs-amplify-hosting.md)
- [Steps to migrate your app](./migrate-app.md)
- [Transfer your custom domain from Amplify Hosting](./migrate-custom-domain.md)
