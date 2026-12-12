---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/handling-callbacks.html
---

# Handling event callbacks

## Signature / Usage

> [!NOTE]
> If you're new to Amazon Cognito Sync, use [AWS AppSync](https://aws.amazon.com/appsync/). Like Amazon Cognito Sync, AWS AppSync is a service for synchronizing application data across devices.
> It enables user data like app preferences or game state to be synchronized. It also extends these capabilities by allowing multiple users to synchronize and collaborate in real time on shared data.

As an Amazon Cognito Sync developer, you can implement various callbacks to handle different synchronization events and scenarios. The `SyncCallback` interface in the Android SDK configures notifications about dataset synchronization, including `onSuccess()` when a dataset is successfully downloaded, `onFailure()` when an exception occurs, and `onConflict()` to resolve conflicts between local and remote data.

In the iOS SDK, you can register for similar notifications like `AWSCognitoDidStartSynchronizeNotification` and set handlers like the `AWSCognitoRecordConflictHandler` for conflict resolution. The JavaScript, Unity, and Xamarin platforms have analogous callback mechanisms. When you implement these callbacks, your application can gracefully handle the various synchronization events and scenarios that can occur when using Amazon Cognito Sync.

### JavaScript

**Synchronization callbacks**

When performing a synchronize() on a dataset, you can optionally specify callbacks to handle each of the following states:

```javascript
dataset.synchronize({

   onSuccess: function(dataset, newRecords) {
      //...
   },

   onFailure: function(err) {
      //...
   },

   onConflict: function(dataset, conflicts, callback) {
      //...
   },

   onDatasetDeleted: function(dataset, datasetName, callback) {
      //...
   },

  onDatasetMerged: function(dataset, datasetNames, callback) {
      //...
  }

});
```

**onSuccess()**

The `onSuccess()` callback is triggered when a dataset is successfully updated from the sync store. If you do not define a callback, the synchronization will succeed silently.

```javascript
onSuccess: function(dataset, newRecords) {
   console.log('Successfully synchronized ' + newRecords.length + ' new records.');
}
```

**onFailure()**

`onFailure()` is called if an exception occurs during synchronization. If you do not define a callback, the synchronization will fail silently.

```javascript
onFailure: function(err) {
   console.log('Synchronization failed.');
   console.log(err);
}
```

**onConflict()**

Conflicts may arise if the same key has been modified on the local store and in the sync store. The `onConflict()` method handles conflict resolution. If you don't implement this method, the synchronization will be aborted when there is a conflict.

**onDatasetDeleted()**

When a dataset is deleted, the Amazon Cognito client uses the `onDatasetDeleted()` callback to decide whether the local cached copy of the dataset should be deleted too. By default, the dataset is not deleted.

```javascript
onDatasetDeleted: function(dataset, datasetName, callback) {

   // Return true to delete the local copy of the dataset.
   // Return false to handle deleted datasets outside the synchronization callback.

   return callback(true);

}
```

**onDatasetMerged()**

When two previously unconnected identities are linked together, all of their datasets are merged. Applications are notified of the merge through the `onDatasetsMerged()` callback.

```javascript
onDatasetMerged: function(dataset, datasetNames, callback) {

   // Return true to continue the synchronization process.
   // Return false to handle dataset merges outside the synchronization callback.

   return callback(false);

}
```

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/handling-callbacks.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/handling-callbacks.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Dropped languages: Android, Unity, Xamarin, iOS - Objective-C, iOS - Swift (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Source inconsistency: the source says "Applications are notified of the merge through the `onDatasetsMerged()` callback" under **onDatasetMerged()**, while its code defines `onDatasetMerged`, and the synchronize example lists `onDatasetMerged`. The text and the code are kept as in the source.
- Omitted: the `onConflict()` code example, because its commented custom-logic lines contain the misspelled method `resovleWithValue` and an unclosed `push(` call that cannot be verified against the SDK here. The `onConflict` stub in the `synchronize()` example above remains.
- Deprecated: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sync-availability-change.html (retrieved 2026-12-11) states "Amazon Cognito Sync is no longer open to new customers."
- Source: the two introductory paragraphs above (naming `SyncCallback`, `onSuccess()` / `onFailure()` / `onConflict()`, `AWSCognitoDidStartSynchronizeNotification` and `AWSCognitoRecordConflictHandler`) are the official wording of https://docs.aws.amazon.com/cognito/latest/developerguide/handling-callbacks.md (retrieved 2026-12-11), kept verbatim. They name Android and iOS SDK APIs although the Android and iOS sections are dropped from this page (see Dropped languages); only the JavaScript section remains.
- Mechanical change: heading levels are shifted under the template sections; the Note call-out is written as a GitHub alert; the wording is unchanged.

## Related

- [README](./README.md)
- [Amazon Cognito Sync](./cognito-sync.md)
- [Synchronizing data across clients](./synchronizing-data.md)
- [Implementing push synchronization](./push-sync.md)
