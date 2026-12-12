---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/synchronizing-data.html
---

# Synchronizing data across clients

## Signature / Usage

> [!NOTE]
> If you're new to Amazon Cognito Sync, use [AWS AppSync](https://aws.amazon.com/appsync/). Like Amazon Cognito Sync, AWS AppSync is a service for synchronizing application data across devices.
> It enables user data like app preferences or game state to be synchronized. It also extends these capabilities by allowing multiple users to synchronize and collaborate in real time on shared data.

With Amazon Cognito, you can save user data in datasets that contain key-value pairs. Amazon Cognito associates this data with an identity in your identity pool so that your app can access it across logins and devices. To sync this data between the Amazon Cognito service and an end user’s devices, invoke the synchronize method. Each dataset can have a maximum size of 1 MB. You can associate up to 20 datasets with an identity.

The Amazon Cognito Sync client creates a local cache for the identity data. When your app reads and writes keys, it communicates with this local cache . This communication guarantees that all changes you make on the device are immediately available on the device, even when you are offline. When the synchronize method is called, changes from the service are pulled to the device, and any local changes are pushed to the service. At this point, the changes are available to other devices to synchronize.

### Getting started with Amazon Cognito Sync

> [!NOTE]
> If you're new to Amazon Cognito Sync, use [AWS AppSync](https://aws.amazon.com/appsync/). Like Amazon Cognito Sync, AWS AppSync is a service for synchronizing application data across devices.
> It enables user data like app preferences or game state to be synchronized. It also extends these capabilities by allowing multiple users to synchronize and collaborate in real time on shared data.

> [!NOTE]
> The code examples in this section use the Amazon Cognito Sync client in the archived AWS Mobile SDK (for Android, iOS, Unity, and Xamarin/.NET). That Mobile SDK is no longer maintained and its packages are not available in current package repositories. The examples remain for existing customers who still integrate against that SDK. For new development, use [AWS AppSync](https://aws.amazon.com/appsync/).

Amazon Cognito Sync is an AWS service and client library that enable cross-device syncing of application-related user data. You can use it to synchronize user profile data across mobile devices and web applications. The client libraries cache data locally so your app can read and write data regardless of device connectivity status. When the device is online, you can synchronize data, and if you set up push sync, notify other devices immediately that an update is available.

#### Set up an identity pool in Amazon Cognito

Amazon Cognito Sync requires an Amazon Cognito identity pool to provide user identities. Before you use Amazon Cognito Sync you must first set up an identity pool. To create an identity pool and install the SDK, see [Getting started with Amazon Cognito identity pools](https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-with-identity-pools.html).

#### Store and sync data

After you have set up your identity pool and installed the SDK, you can start storing and syncing data between devices. For more information, see [Synchronizing data across clients](https://docs.aws.amazon.com/cognito/latest/developerguide/synchronizing-data.html).

### Initializing the Amazon Cognito Sync client

To initialize the Amazon Cognito Sync client, you must first create a credentials provider. The credentials provider acquires temporary AWS credentials to make it possible for your app to access your AWS resources. You also must import the necessary header files. Use the following steps to initialize the Amazon Cognito Sync client.

#### JavaScript

1. Download the [Amazon Cognito Sync Manager for JavaScript](https://github.com/aws/amazon-cognito-js).

1. Include the Sync Manager library in your project.

1. Create a credentials provider, following the instructions in [Getting credentials](https://docs.aws.amazon.com/cognito/latest/developerguide/getting-credentials.html).

1. Initialize the Sync Manager as follows:

   ```javascript
   var syncManager = new AWS.CognitoSyncManager();
   ```

### Understanding datasets

Amazon Cognito organizes user profile data into datasets. Each dataset can contain up to 1MB of data in the form of key-value pairs. A dataset is the most granular entity that you can synchronize. Read and write operations performed on a dataset only affect the local store until the synchronize method is invoked. Amazon Cognito identifies a dataset by a unique string. You can create a new dataset or open an existing one as follows.

#### JavaScript

```javascript
syncManager.openOrCreateDataset('myDatasetName', function(err, dataset) {
   // ...
});
```

### Reading and writing data in datasets

Amazon Cognito datasets function as dictionaries, with values accessible by key. You can read, add, or modify keys and values of a dataset just as if the dataset were a dictionary, as shown in the following examples.

Note that values you write to a dataset only affect the local cached copy of the data until you call the synchronize method.

### Synchronizing local data with the sync store

#### JavaScript

The `synchronize` method compares local cached data to the data stored in the Amazon Cognito Sync store. Remote changes are pulled from the Amazon Cognito Sync store; conflict resolution is invoked if any conflicts occur; and updated values on the device are pushed to the service. To synchronize a dataset, call its `synchronize` method:

```javascript
dataset.synchronize();
```

To learn more about dataset synchronization and the different callbacks, see [Handling event callbacks](https://docs.aws.amazon.com/cognito/latest/developerguide/handling-callbacks.html).

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/synchronizing-data.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/synchronizing-data.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-with-cognito-sync.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-with-cognito-sync.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10): merged as "Getting started with Amazon Cognito Sync" (decision 2026-12-02).
- Dropped languages: Android, Unity, Xamarin, iOS - Objective-C, iOS - Swift (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Omitted: the `### JavaScript` code block of "Reading and writing data in datasets" (the `get`, `put` and `remove` calls), because its `remove` callback logs `success`, a variable that is not defined in the example, so the block does not run as written. The section's introductory text is kept.
- Omitted: the section that shows how to remove keys from a dataset, because the source has code only for the dropped languages there.
- Deprecated: https://docs.aws.amazon.com/cognito/latest/developerguide/getting-started-with-cognito-sync.html (retrieved 2026-12-11) states "That Mobile SDK is no longer maintained and its packages are not available in current package repositories."
- Deprecated: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sync-availability-change.html (retrieved 2026-12-11) states "Amazon Cognito Sync is no longer open to new customers."
- Mechanical change: heading levels are shifted under the template sections; the Note call-outs are written as GitHub alerts; the wording is unchanged.

## Related

- [README](./README.md)
- [Amazon Cognito Sync](./cognito-sync.md)
- [Handling event callbacks](./handling-callbacks.md)
- [Implementing push synchronization](./push-sync.md)
- [Implementing Amazon Cognito Sync streams](./cognito-streams.md)
