---
source: https://firebase.google.com/docs/firestore
---

# Cloud Firestore overview

Cloud Firestore is a flexible, scalable NoSQL cloud database for mobile, web and server development. It keeps data in sync across client apps through realtime listeners and offers offline support for mobile and web.

## Signature / Usage

Write a document with the modular Web SDK. Snippet taken from <https://firebase.google.com/docs/firestore/manage-data/add-data>.

```javascript
import { doc, setDoc } from "firebase/firestore";

// Add a new document in collection "cities"
await setDoc(doc(db, "cities", "LA"), {
  name: "Los Angeles",
  state: "CA",
  country: "USA"
});
```

## Options / Props

| Capability | Description |
| --- | --- |
| Flexibility | Documents organized into collections; documents can hold nested objects and subcollections |
| Expressive querying | Retrieve single documents or all documents matching query parameters; chained filters combined with filtering and sorting |
| Realtime updates | Data synchronization to any connected device, plus efficient one-time fetch queries |
| Offline support | Cached data can be written, read, listened to and queried offline; local changes sync when back online |
| Designed to scale | Automatic multi-region replication, strong consistency, atomic batch operations, ACID transactions |
| MongoDB compatibility | MongoDB-compatible API in Firestore Enterprise edition |

## Notes

- Two editions: Firestore Standard edition and Firestore Enterprise edition.
- Apple, Android and web apps access it directly through native SDKs; native Node.js, Java, Python, Unity, C++ and Go SDKs and REST / RPC APIs are also available.
- Protect data with Firebase Authentication and Cloud Firestore Security Rules (Android, Apple, JavaScript) or with IAM (server-side languages).
- Implementation path: integrate the SDKs, secure the data, add data, get data.
- Source: https://firebase.google.com/docs/firestore (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Data model](./data-model.md)
- [Add data](./manage-data-add-data.md)
- [Get data](./query-data-get-data.md)
- [Client libraries](./client-libraries.md)
