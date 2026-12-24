---
source: https://docs.aws.amazon.com/amplify/latest/userguide/frameworks.html
---

# Frameworks

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

Amplify supports multiple web frameworks. For example, you can host a single-page app that you build with React and Vite, Vue, or Angular. You can also host a server-rendered app that you build with Next.js, Nuxt, Astro, or SvelteKit. Amplify detects your framework, so you get the correct build settings when you create an app. This applies in the Amplify console. It also applies in the Amplify CLI when you run `aws amplifygen3 create` or `aws amplifygen3 local init`. If you have an `amplify.jsonc` file, your configuration file settings always take priority. For more information about the `amplify.jsonc` configuration file, see [Configuration reference](https://docs.aws.amazon.com/amplify/latest/userguide/yml-specification-syntax.html).

Snippet taken from https://docs.aws.amazon.com/amplify/latest/userguide/ssr-amplify-support.html

```bash
# Add Amplify to your Next.js app
aws amplifygen3 create
```

To create and deploy your first app, see [Get started with Amplify](https://docs.aws.amazon.com/amplify/latest/userguide/getting-started.html).

The following frameworks have Amplify adapters. An adapter is required only to run a framework’s server-side rendering (SSR) code. A framework’s static output deploys without an adapter.
- [Astro](https://docs.aws.amazon.com/amplify/latest/userguide/astro-support.html) 
- [Next.js](https://docs.aws.amazon.com/amplify/latest/userguide/ssr-amplify-support.html) 
- [Nuxt](https://docs.aws.amazon.com/amplify/latest/userguide/nuxt-support.html) 
- [SvelteKit](https://docs.aws.amazon.com/amplify/latest/userguide/sveltekit-support.html) 

The following frameworks are automatically detected in your source code. When you create an app that uses one of these frameworks, Amplify fills in the install, build, and output build settings for you.
- Next.js
- Nuxt
- React Router
- Remix
- SvelteKit
- Redwood
- Astro
- Gatsby
- SolidStart
- Vite
- VuePress
- VitePress
- Docusaurus
- Eleventy
- Angular
- Vue
- Webpack
- Meteor
- Hydrogen (Shopify)
- TanStack Start
- Analog
- Create React App
- Svelte

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/frameworks.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/frameworks.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Snippet taken from https://docs.aws.amazon.com/amplify/latest/userguide/ssr-amplify-support.html (retrieved 2026-12-24): the source page has no code, so the `aws amplifygen3 create` example is borrowed: this page says that Amplify detects your framework when you run that command.
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; the wording is unchanged.
- Omitted: the **Topics** link list at the end of the source page.

## Related

- [README](./README.md)
- [Next.js](./ssr-amplify-support.md)
- [Nuxt](./nuxt-support.md)
- [Astro](./astro-support.md)
- [SvelteKit](./sveltekit-support.md)
- [Tutorial: Deploy a website](../getting-started/getting-started.md)
