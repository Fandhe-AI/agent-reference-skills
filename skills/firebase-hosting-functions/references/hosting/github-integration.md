---
source: https://firebase.google.com/docs/hosting/github-integration
---

# Deploy to live and preview channels with GitHub pull requests

A GitHub Action deploys each pull request to a preview channel, comments the URL, and can deploy to live on merge.

## Signature / Usage

You need admin permissions on the GitHub repository, with Hosting set up in your local copy.

If Hosting is not set up:

```
firebase init hosting
```

If it is already set up, add only the GitHub Action:

```
firebase init hosting:github
```

The command creates a service account with permission to deploy to Hosting, uploads its JSON key as a GitHub secret, and writes workflow YAML files. Commit them on a new branch, publish, and merge; subsequent pull requests get their own preview URL, which stays the same across commits.

The action can be configured further, for example the preview expiry or a non-live channel on merge: see the [action repository](https://github.com/marketplace/actions/deploy-to-firebase-hosting).

> [!NOTE]
> **Note:** `firebase init hosting:github` creates a service account key and fails when `constraints/iam.disableServiceAccountKeyCreation` is enforced. For keyless deploys, configure the workflow manually with Workload Identity Federation (see the [action README](https://github.com/FirebaseExtended/action-hosting-deploy#authenticate-with-workload-identity-federation-recommended)).

## Notes

- Prefer keyless Workload Identity Federation, which the action README recommends, over a long-lived JSON key.
- The action README references actions by tag (`@v0`). Pin third-party actions, including this one, to a full commit SHA, and give the workflow and service account only the permissions they need.
- Preview URLs use the *real* backend resources of the project. Be careful with workflows that expose credentials to pull requests from untrusted forks.
- Source: https://firebase.google.com/docs/hosting/github-integration (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Manage channels, releases, and versions](./manage-hosting-resources.md)
- [Get started with Firebase Hosting](./quickstart.md)
