---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sync-availability-change.html
---

# Amazon Cognito Sync availability change

## Signature / Usage

Amazon Cognito Sync is no longer open to new customers. For alternatives to Amazon Cognito Sync, please explore [AWS AppSync](https://docs.aws.amazon.com/appsync/) and [DynamoDB](https://docs.aws.amazon.com/dynamodb/).

This page provides information about Amazon Cognito Sync changes and includes alternatives for Amazon Cognito Sync customers.

[AWS AppSync](https://aws.amazon.com/appsync/) is a serverless service that lets developers create and manage GraphQL APIs. [DynamoDB](https://aws.amazon.com/dynamodb/) is a key-value store for per-user data such as profiles, preferences, and application settings. Migration from Amazon Cognito Sync requires data transfer and updates to your applications to the different APIs and query patterns by the new service.

If you have additional questions, contact [AWS Support](https://aws.amazon.com/support/).

Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/synchronizing-data.html

```javascript
dataset.synchronize();
```

### Frequently asked questions

What does this mean for the service?  
Amazon Cognito Sync will no longer be accepting new customers. The service will continue to operate for existing customers but there will be no new feature development.

How will existing customers be impacted?  
Existing customers will not experience any disruption to their workloads. You can continue using Amazon Cognito Sync as normal.

What are the recommended alternatives to Amazon Cognito Sync?  

- [AWS AppSync](https://aws.amazon.com/appsync/) – For real-time data synchronization across devices with GraphQL APIs.
- [DynamoDB](https://aws.amazon.com/dynamodb/) – For simple key-value user data storage (profiles, preferences, settings).

How do I migrate my data?  
Migration requires updating your data schema, migrating data from the Amazon Cognito Sync store to your chosen alternative, and updating client applications to use the new services.

How can I get help if I have issues?  
If you have questions about this, contact [AWS Support](https://aws.amazon.com/support/).

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sync-availability-change.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sync-availability-change.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/synchronizing-data.html (retrieved 2026-12-11): the source page has no code, so the call that synchronizes a dataset is borrowed; this page is about the availability of the service that this call belongs to.
- Deprecated: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sync-availability-change.html (retrieved 2026-12-11) states "Amazon Cognito Sync is no longer open to new customers."
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-`; the wording is unchanged.

## Related

- [README](./README.md)
- [Amazon Cognito Sync](./cognito-sync.md)
- [Synchronizing data across clients](./synchronizing-data.md)
