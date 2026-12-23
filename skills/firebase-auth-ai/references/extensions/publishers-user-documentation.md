---
source: https://firebase.google.com/docs/extensions/publishers/user-documentation
---

# Write user documentation for an extension

Every extension needs `PREINSTALL.md`, `POSTINSTALL.md`, and `CHANGELOG.md`; a repository `README` and longer guides are optional.

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. Installed extensions keep running, but users can no longer update, reconfigure, or uninstall them with the console or the CLI, or download their configuration, after that date. Extension authors: see [migrate for publishers](./publishers-migrate.md).

## Signature / Usage

`ext:dev:init` doesn't generate a README. This command builds one from `extension.yaml` and `PREINSTALL.md`; the redirect **overwrites `README.md`**, so check the directory first.

```
firebase ext:info ./path/to/extension --markdown > README.md
```

Template for install information to add to the README:

````
---

## 🧩 Install this extension

### Console

[![Install this extension in your Firebase project](https://www.gstatic.com/mobilesdk/210513_mobilesdk/install-extension.png "Install this extension in your Firebase project")][install-link]

[install-link]: https://console.firebase.google.com/project/_/extensions/install?ref=publisher_id/extension_name

### Firebase CLI

```bash
firebase ext:install publisher_id/extension_name --project=[your-project-id]
```

> Learn more about installing extensions in the Firebase Extensions documentation:
> [console](https://firebase.google.com/docs/extensions/install-extensions?platform=console),
> [CLI](https://firebase.google.com/docs/extensions/install-extensions?platform=cli)

---
````

## Options / Props

| File | Content | Shown |
| --- | --- | --- |
| `PREINSTALL.md` | Overview: full functionality, prerequisites, pre- and post-installation tasks (brief), billing implications. No parameter values | Console, extensions.dev, source repo, generated README |
| `POSTINSTALL.md` | Required post-install tasks (such as security rules, client code), how to try and trigger it, monitoring | Console (installed instance), source repo |
| `CHANGELOG.md` | Changes per version, each under a `##` header | Console and CLI on upgrade (only the changes that would apply), source repo |

| `POSTINSTALL` reference | Value after installation |
| --- | --- |
| `${param:PARAMETER_NAME}` | Configured parameter value |
| `${function:function-name.location}` | Deployed location, such as `us-central1` |
| `${function:function-name.name}` | Deployed name: `ext-extension-instance-id-function-name` |
| `${function:function-name.url}` | HTTP functions only: `https://deployment-location-project-id.cloudfunctions.net/name-of-final-deployed-function` |

## Notes

- Source: https://firebase.google.com/docs/extensions/publishers/user-documentation (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date and its effects)
- `function-name` is the resource's [`name`](./publishers-functions.md) in `extension.yaml`. Function variables work only in `POSTINSTALL`.
- Examples: the [official extensions](https://github.com/firebase/extensions).

### PREINSTALL

Keep it under one page if possible, give only what users must know before installing, put details in `POSTINSTALL`, and mention supporting tools. List **all** Google and non-Google billed services ([Google Cloud prices](https://cloud.google.com/pricing/list), [Firebase pricing](https://firebase.google.com/pricing)). Boilerplate:

```
Billing

This extension uses other Firebase or Google Cloud services which may have
  associated charges:

*   <list Google services / products that your extension uses>
*   <list Firebase services that your extension uses>
*   Cloud Secret Manager <if the extension uses secret params>
*   Cloud Functions

When you use Firebase Extensions, you're only charged for the underlying
resources that you use. A paid-tier billing plan is only required if the
extension uses a service that requires a paid-tier plan, for example calling to
a Google Cloud API or making outbound network requests to non-Google services.
All Firebase services offer a no-cost tier of usage.
[Learn more about Firebase billing.](https://firebase.google.com/pricing.md.txt)

<Applicable info about billing implications for non-Google services, such as:>
Usage of this extension also requires you to have a <non-Google-service> account.
You are responsible for any associated costs with your usage of <non-Google-service>.
```

The boilerplate says a paid plan is only needed for some services, while the [user page](./overview-use-extensions.md) says installing an extension requires the Blaze plan. Check before reusing it.

### POSTINSTALL

Keep it concise, use headings, put detailed workflows on your site or in extra files, and put long values (paths, URLs) at the ends of sentences. Review the rendering by installing into a real project. Monitoring boilerplate:

```
Monitoring

As a best practice, you can
[monitor the activity](https://firebase.google.com/docs/extensions/manage-installed-extensions_community#monitor)
of your installed extension, including checks on its health, usage, and logs.
```

Triggering instructions:

- **Event-triggered:** describe a change to make in the console (such as adding an Authentication user and observing the new Firestore document) or client code, linking official API docs and samples.
- **HTTP-triggered:** give the *deployed* function name or URL, not the `extension.yaml` name, since instances are renamed.

For `onRequest`:

```
To trigger this extension, make a request to or visit the following URL:
**`${function:yourFunction.url}`**.
```

For `onCall`:

```
This extension is implemented as an HTTP callable function. To call it from your client app,
follow the instructions in the
[callable functions documentation](https://firebase.google.com/docs/functions/callable.md.txt#call_the_function).
The name of the function to call is **`${function:yourFunction.name}`**,
and its region is **`${function:yourFunction.location}`**.
```

**Important:** users must make an HTTP-triggered extension's functions publicly accessible before use, so document that. The official page points to its boilerplate for the steps, but the samples don't include them.

### CHANGELOG

```
## Version 0.1.3

feature - Support deletion of directories (issue #148).

## Version 0.1.2

feature - Add a new param for recursively deleting subcollections in Cloud
Firestore (issue #14).

fixed - Fixed "cold start" errors experienced when the extension runs after a
period of inactivity (issue #48).

## Version 0.1.1

Initial release of the _Delete User Data_ extension.
```

## Related

- [Upload and publish](./publishers-upload-and-publish.md)
- [Parameters](./publishers-parameters.md)
- [Functions](./publishers-functions.md)
