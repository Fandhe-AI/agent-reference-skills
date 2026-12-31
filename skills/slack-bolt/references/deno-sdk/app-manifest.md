---
source: https://docs.slack.dev/tools/deno-slack-sdk/guides/using-the-app-manifest
---

# App manifest

`manifest.ts` in the project root configures the app's name, scopes, workflows, datastores, and other properties.

## Signature / Usage

```javascript
import { Manifest } from "deno-slack-sdk/mod.ts";
import GreetingWorkflow from "./workflows/greeting_workflow.ts";

export default Manifest({
  name: "deno-hello-world",
  description:
    "A sample that demonstrates using a function, workflow and trigger to send a greeting",
  icon: "assets/default_new_app_icon.png",
  workflows: [GreetingWorkflow],
  outgoingDomains: [],
  features: {
    appHome: {
      messagesTabEnabled: false,
      messagesTabReadOnlyEnabled: false,
    },
  },
  botScopes: ["commands", "chat:write", "chat:write.public"],
});
```

## Options / Props

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `name` | String | yes | Internal app name; spaces allowed |
| `description` | String | yes | Short text that helps users decide |
| `icon` | String | yes | Relative path to an image; used only on `slack deploy` |
| `botScopes` | Array of Strings | yes | Bot scopes the functions need |
| `displayName` | String | no | Shown name differing from `name` |
| `longDescription` | String | no | Detailed description |
| `backgroundColor` | String | no | Hex color, e.g. `#000000` |
| `functions` | Array | no | Functions the app uses |
| `workflows` | Array | no | Workflows the app uses |
| `outgoingDomains` | Array of Strings | no | External domains the app calls (since `v1.15.0`) |
| `events` | Array | no | Message metadata event structures |
| `types` | Array | no | Custom types |
| `datastores` | Array | no | Datastores |
| `externalAuthProviders` | Array | no | [OAuth2 providers](./external-authentication.md) |
| `features` | Object | no | App features such as `appHome` |

## Notes

- Calls to `slack.com` need no `outgoingDomains` entry; other domains do, or the request fails with `PermissionDenied: Detected missing network permissions`.
- A function used as a step of a workflow listed in `workflows` is registered by `Manifest` automatically. List in `functions` the ones no coded workflow uses, such as custom steps for Workflow Builder. Defining functions in their own files under `/functions` is recommended.
- Corrected from the official docs: the guide says every function must be declared; `Manifest` also registers the functions of workflow steps (https://github.com/slackapi/deno-slack-sdk/blob/main/src/manifest/mod.ts).
- The Messages tab is enabled and read-only by default; set `features.appHome` to change this.

## Related

- [Deployment, collaboration, environment variables](./deployment.md)
- [Types](./types.md)
- [Message metadata events](./message-metadata-events.md)
