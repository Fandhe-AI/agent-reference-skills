---
source: https://firebase.google.com/docs/firestore/solutions/role-based-access
---

# Role-based access control

A collaborative writing app where each story has an owner, writers, commenters and readers, enforced with Security Rules.

## Signature / Usage

`/stories/{storyid}` stores a `roles` map of user ID to role:

```
{
  title: "A Great Story",
  content: "Once upon a time ...",
  roles: {
    alice: "owner",
    bob: "reader",
    david: "writer",
    jane: "commenter"
    // ...
  }
}
```

`/stories/{storyid}/comments/{commentid}`:

```
{
  user: "alice",
  content: "I think this is a great story!"
}
```

Final rules: owners create and delete, writers change content only, all roles read, commenters and above add comments:

```
service cloud.firestore {
   match /databases/{database}/documents {
     match /stories/{story} {
        function isSignedIn() {
          return request.auth != null;
        }

        function getRole(rsc) {
          return rsc.data.roles[request.auth.uid];
        }

        function isOneOfRoles(rsc, array) {
          return isSignedIn() && (getRole(rsc) in array);
        }

        function isValidNewStory() {
          return request.resource.data.roles[request.auth.uid] == 'owner';
        }

        function onlyContentChanged() {
          // Ensure that title and roles are unchanged and that no new
          // fields are added to the document.
          return request.resource.data.title == resource.data.title
            && request.resource.data.roles == resource.data.roles
            && request.resource.data.keys() == resource.data.keys();
        }

        // Split writing into creation, deletion, and updating. Only an
        // owner can create or delete a story but a writer can update
        // story content.
        allow create: if isValidNewStory();
        allow delete: if isOneOfRoles(resource, ['owner']);
        allow update: if isOneOfRoles(resource, ['owner'])
                      || (isOneOfRoles(resource, ['writer']) && onlyContentChanged());
        allow read: if isOneOfRoles(resource, ['owner', 'writer', 'commenter', 'reader']);

        match /comments/{comment} {
          allow read: if isOneOfRoles(get(/databases/$(database)/documents/stories/$(story)),
                                      ['owner', 'writer', 'commenter', 'reader']);
          allow create: if isOneOfRoles(get(/databases/$(database)/documents/stories/$(story)),
                                        ['owner', 'writer', 'commenter'])
                        && request.resource.data.user == request.auth.uid;
        }
     }
   }
}
```

## Options / Props

| Role | Read | Comment | Edit content | Manage access, delete |
| --- | --- | --- | --- | --- |
| reader | yes | no | no | no |
| commenter | yes | yes | no | no |
| writer | yes | yes | yes | no |
| owner | yes | yes | yes | yes |

## Notes

- Rules assume Firebase Authentication (`request.auth.uid`).
- Each `get()` in the comment rules is a billed read.
- Server client libraries bypass rules; protect them with IAM. For REST the authorization depends on the credentials.
- Several roles writing the same document with different limits gets hard to manage; consider splitting documents, or a separate collection for large groups.
- The intermediate steps of the official page are not shown; the final rules contain them.
- Version: the rules examples without a `rules_version` line run as version 1, the default. They do not need a version 2 feature. In your own file, put `rules_version = '2';` on the first line.
- Source: https://firebase.google.com/docs/firestore/use-rest-api (REST authorization, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/firestore/solutions/role-based-access (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Rules and Authentication](../rules/rules-and-auth.md)
- [Test rules with the emulator](./security-test-rules-emulator.md)
