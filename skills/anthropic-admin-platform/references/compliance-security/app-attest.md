<!-- source: https://platform.claude.com/docs/en/manage-claude/app-attest / last verified: 2026-12-10 -->

# App Attest for iOS and macOS apps

Let genuine installations of your iOS or macOS app call the Claude API directly from the device without shipping an API key or running a proxy, using Apple's App Attest service; usage bills to your workspace. Used through the Claude for Foundation Models Swift package (beta, requires OS 27 betas).

## Signature / Usage

Setup (needs Apple Developer Team ID and the admin role in your Claude Console organization):

1. In Xcode, add the **App Attest** capability under Signing & Capabilities.
2. In Claude Console, open the App integrations page (`platform.claude.com/keys/app-integrations`) > **Create app integration**; enter a name, select the workspace to bill (each integration belongs to one workspace, not changeable later), then enter the Apple Developer Team ID and up to 32 bundle IDs.
3. Copy the client ID (`clid_...`) from the integration's Overview tab and pass it to `.appAttest(clientID:)` in the Claude for Foundation Models package.

## Notes

- Requires a physical device (Simulator and hardware without a Secure Enclave cannot attest); use an API key during Simulator development.
- Available only when the app sends requests to the Claude API at `api.anthropic.com` — not through Amazon Bedrock, Google Cloud, or Microsoft Foundry.
- Issued tokens are workspace-scoped, expire after one hour, can only send messages and count tokens, and carry no end-user identity (App Attest identifies the app, not the person).
- Revoking an app integration (Console > App integrations > row **More actions** > Revoke) revokes outstanding tokens and blocks new token requests for every bundle ID in the integration; the list spans all workspaces (filter by Workspace). Revocation is permanent, so create a new integration to restore access.
- Source: https://platform.claude.com/docs/en/manage-claude/app-attest (retrieved 2026-12-10)

## Related

- [api-and-data-retention.md](./api-and-data-retention.md)
