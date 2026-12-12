---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sync.html
---

# Amazon Cognito Sync

## Signature / Usage

> [!NOTE]
> Amazon Cognito Sync is no longer open to new customers. For alternatives to Amazon Cognito Sync, please explore [AWS AppSync](https://docs.aws.amazon.com/appsync/) and [DynamoDB](https://docs.aws.amazon.com/dynamodb/). [Learn more](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sync-availability-change.html).

> [!NOTE]
> If you're new to Amazon Cognito Sync, use [AWS AppSync](https://aws.amazon.com/appsync/). Like Amazon Cognito Sync, AWS AppSync is a service for synchronizing application data across devices.
> It enables user data like app preferences or game state to be synchronized. It also extends these capabilities by allowing multiple users to synchronize and collaborate in real time on shared data.

Amazon Cognito Sync is an AWS service and client library that makes it possible to sync application-related user data across devices. Amazon Cognito Sync can synchronize user profile data across mobile devices and the web without using your own back end. The client libraries cache data locally so that your app can read and write data regardless of device connectivity status. When the device is online, you can synchronize data. If you set up push sync, you can notify other devices immediately that an update is available.

For information about Amazon Cognito Identity region availability, see [AWS Service Region Availability](http://aws.amazon.com/about-aws/global-infrastructure/regional-product-services/).

Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/synchronizing-data.html

```javascript
var syncManager = new AWS.CognitoSyncManager();
```

### Legacy

> [!IMPORTANT]
> Amazon Cognito Sync is closed to new customers. If you are starting a new application, use a current alternative such as [AWS AppSync](https://docs.aws.amazon.com/appsync/) and [DynamoDB](https://docs.aws.amazon.com/dynamodb/) instead. The content in this section is retained for customers with existing Amazon Cognito Sync implementations.

This section collects earlier-generation Amazon Cognito features. Amazon Cognito Sync is closed to new customers, as noted above. The classic hosted UI is an earlier branding version that you can still select per app client, but managed login is the current branding version for new work; to move an app client from the classic hosted UI to managed login, see [Migrating from the classic hosted UI to managed login](https://docs.aws.amazon.com/cognito/latest/developerguide/migrate-classic-hosted-ui-to-managed-login.html).

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sync.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sync.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/legacy.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/legacy.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10): merged as "Legacy" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/synchronizing-data.html (retrieved 2026-12-11): the source page has no code, so the initialization of the Amazon Cognito Sync client is borrowed; this page introduces that service and client library.
- Deprecated: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sync.html (retrieved 2026-12-11) states "Amazon Cognito Sync is no longer open to new customers."
- Deprecated: https://docs.aws.amazon.com/cognito/latest/developerguide/legacy.html (retrieved 2026-12-11) states "Amazon Cognito Sync is closed to new customers."
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists are omitted (the pages are listed under Related); the Note and Important call-outs are written as GitHub alerts; the wording is unchanged.
- The "Legacy" section of the source is also the parent of the classic hosted UI page; see [Customizing hosted UI (classic) branding](./hosted-ui-classic-branding.md).

## Related

- [README](./README.md)
- [Amazon Cognito Sync availability change](./cognito-sync-availability-change.md)
- [Synchronizing data across clients](./synchronizing-data.md)
- [Handling event callbacks](./handling-callbacks.md)
- [Implementing push synchronization](./push-sync.md)
- [Implementing Amazon Cognito Sync streams](./cognito-streams.md)
- [Customizing workflows with Amazon Cognito Events](./cognito-events.md)
- [Using Amazon Cognito Sync with identity pools](./identity-pools-sync.md)
- [Customizing hosted UI (classic) branding](./hosted-ui-classic-branding.md)
